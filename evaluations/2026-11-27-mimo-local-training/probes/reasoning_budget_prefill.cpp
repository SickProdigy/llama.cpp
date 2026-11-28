// Standalone diagnostic linked against the unmodified pinned CPU libraries.
#include "reasoning-budget.h"
#include "llama.h"

#include <cmath>
#include <cstdio>
#include <vector>

int main() {
    constexpr llama_token start = 100;
    constexpr llama_token end = 101;
    constexpr llama_token newline = 198;

    auto * sampler = common_reasoning_budget_init(nullptr, {{start}}, {{end}}, {end}, 0);
    llama_sampler_accept(sampler, start);
    const auto after_start = common_reasoning_budget_get_state(sampler);
    llama_sampler_accept(sampler, newline);
    const auto after_newline = common_reasoning_budget_get_state(sampler);

    std::vector<llama_token_data> candidates;
    for (llama_token token = 0; token <= newline; ++token) {
        candidates.push_back({token, 1.0f, 0.0f});
    }
    llama_token_data_array logits{candidates.data(), candidates.size(), -1, false};
    llama_sampler_apply(sampler, &logits);
    size_t finite = 0;
    llama_token selected = -1;
    for (const auto & candidate : candidates) {
        if (std::isfinite(candidate.logit)) {
            ++finite;
            selected = candidate.id;
        }
    }
    const bool forced_end = after_start == REASONING_BUDGET_FORCING
        && after_newline == REASONING_BUDGET_FORCING && finite == 1 && selected == end;
    const bool end_match = common_reasoning_budget_get_end_match(sampler) != nullptr;
    llama_sampler_free(sampler);

    auto * closed = common_reasoning_budget_init(nullptr, {{start}}, {{end}}, {end}, 0);
    llama_sampler_accept(closed, start);
    llama_sampler_accept(closed, end);
    const bool closed_ok = common_reasoning_budget_get_state(closed) == REASONING_BUDGET_DONE
        && common_reasoning_budget_get_end_match(closed) != nullptr;
    llama_sampler_free(closed);

    std::printf("{\"after_start\":%d,\"after_prefill_newline\":%d,"
                "\"finite_candidates\":%zu,\"expected_forced_end_token\":%d,"
                "\"end_match_recorded_after_newline\":%s,\"zero_prefill_forces_end\":%s,"
                "\"already_closed_prompt_control_passed\":%s}\n",
                int(after_start), int(after_newline), finite, int(end),
                end_match ? "true" : "false", forced_end ? "true" : "false",
                closed_ok ? "true" : "false");
    return forced_end && closed_ok ? 0 : 1;
}
