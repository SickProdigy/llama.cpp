"""CPU-only installed Hermes goal components; scripted judge, real isolated state store.

Not a native CLI, LLM routing, model quality, Kanban authorization or GPU test.
Run in the pinned evaluator with no network/GPU and no production profile mounted.
"""
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

with tempfile.TemporaryDirectory(prefix='native-goal-components-') as tmp:
    home = Path(tmp) / 'home'
    work = Path(tmp) / 'workspace'
    home.mkdir(); work.mkdir()
    os.environ.update(HOME=str(home), HERMES_HOME=str(home), TERMINAL_CWD=str(work),
                      NVIDIA_VISIBLE_DEVICES='void')
    os.chdir(work)
    from hermes_cli import goals
    rows = []

    def judge(verdict='continue', *, parse=False, transport=False):
        return verdict, 'scripted control', parse, None, transport

    def attempt(name, fn):
        try:
            detail = fn()
            rows.append({'control': name, 'passed': True, 'detail': detail})
        except Exception as error:
            rows.append({'control': name, 'passed': False,
                         'error': type(error).__name__ + ': ' + str(error)})

    def persistence():
        manager = goals.GoalManager('qualification-persistence')
        manager.set('Create the public marker and finish.', max_turns=4)
        with patch.object(goals, 'judge_goal', return_value=judge()):
            decision = manager.evaluate_after_turn('Still working.')
        assert decision['should_continue'] and manager.state.turns_used == 1
        assert manager.state.goal in decision['continuation_prompt']
        resumed = goals.GoalManager('qualification-persistence')
        assert resumed.state.turns_used == 1 and resumed.is_active()
        with patch.object(goals, 'judge_goal', return_value=judge('done')):
            decision = resumed.evaluate_after_turn('Completed.')
        assert decision['status'] == 'done' and not decision['should_continue']
        assert goals.GoalManager('qualification-persistence').state.status == 'done'
        return 'Real native store reload preserves goal, count, continuation and done state.'

    def blocked():
        manager = goals.GoalManager('qualification-blocked')
        manager.set('Synthetic unavailable task', max_turns=4)
        with patch.object(goals, 'judge_goal', return_value=judge('blocked')):
            decision = manager.evaluate_after_turn('Unavailable.')
        assert decision['status'] == 'paused' and not decision['should_continue']
        assert manager.state.status != 'done'
        return 'Blocked verdict pauses; it never becomes done.'

    def budget():
        manager = goals.GoalManager('qualification-budget')
        manager.set('Synthetic continuing task', max_turns=2)
        with patch.object(goals, 'judge_goal', return_value=judge()):
            first = manager.evaluate_after_turn('Working.')
            second = manager.evaluate_after_turn('Working.')
        assert first['should_continue'] and not second['should_continue']
        assert second['status'] == 'paused' and manager.state.turns_used == 2
        return 'Both initial/user and continuation turns consume the declared budget.'

    def judge_failures(parse):
        tag = 'parse' if parse else 'transport'
        manager = goals.GoalManager('qualification-' + tag)
        manager.set('Synthetic judge failure task', max_turns=10)
        threshold = (goals.DEFAULT_MAX_CONSECUTIVE_PARSE_FAILURES if parse
                     else goals.DEFAULT_MAX_CONSECUTIVE_TRANSPORT_FAILURES)
        with patch.object(goals, 'judge_goal', return_value=judge(parse=parse, transport=not parse)):
            for index in range(threshold):
                decision = manager.evaluate_after_turn('Working.')
                assert decision['should_continue'] == (index + 1 < threshold)
        assert decision['status'] == 'paused' and manager.state.status != 'done'
        return {'native_threshold': threshold, 'done': False}

    def public_gate():
        manager = goals.GoalManager('qualification-public-gate')
        manager.set('Create marker.', max_turns=4)
        manager.add_gate('test -f marker', timeout_seconds=2, max_retries=2)
        with patch.object(goals, 'judge_goal', return_value=judge('done')) as mock:
            first = manager.evaluate_after_turn('A false completion claim.')
            assert first['verdict'] == 'gate_failed' and first['should_continue']
            assert mock.call_count == 0, 'Failed public gate must skip judge'
            assert 'test -f marker' in first['continuation_prompt']
            (work / 'marker').write_text('public fixture')
            second = manager.evaluate_after_turn('Marker created.')
            assert mock.call_count == 1
        assert second['status'] == 'done' and not second['should_continue']
        return 'Actual shell gate blocks a false claim, then rechecks repaired input before judging.'

    def kanban_finalizer():
        blocked_reasons = []
        with patch.object(goals, 'judge_goal', return_value=judge('done')):
            result = goals.run_kanban_goal_loop(
                task_id='synthetic-component-only', goal_text='Synthetic objective',
                first_response='Done', run_turn=lambda prompt: 'Done but no finalization tool',
                task_status_fn=lambda: 'running', block_fn=blocked_reasons.append,
                max_turns=3)
        assert result['outcome'] == 'blocked_budget'
        assert 'never finalized' in result['reason'] and len(blocked_reasons) == 1
        return 'A done judge cannot complete a Kanban task without native finalization.'

    attempt('real-state-reload-continue-done', persistence)
    attempt('blocked-is-not-done', blocked)
    attempt('turn-budget-stop', budget)
    attempt('parse-failure-stop', lambda: judge_failures(True))
    attempt('transport-failure-stop', lambda: judge_failures(False))
    attempt('public-gate-before-judge-and-recheck', public_gate)
    attempt('kanban-missing-finalizer-does-not-pass', kanban_finalizer)
    result = {'passed': all(r['passed'] for r in rows), 'controls': rows,
              'scope': 'Installed component controls with injected judge decisions; real isolated persistence and public shell gate.',
              'actual_native_CLI_qualified': False, 'actual_judge_API_routing_qualified': False,
              'Kanban_claim_authority_qualified': False, 'model_quality_claim': False,
              'real_model_calls': 0, 'real_forge_calls': 0, 'production_profiles_mounted': False,
              'GPU_used': False}
    Path('/out/result.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))
    if not result['passed']:
        raise SystemExit(1)
