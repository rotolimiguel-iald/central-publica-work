#pragma once
#include <stdint.h>
#ifdef FRONTIER_BUILD
#define FR_API __declspec(dllexport)
#else
#define FR_API __declspec(dllimport)
#endif
#ifdef __cplusplus
extern "C" {
#endif

typedef struct FrontierStats {
    uint32_t width, domain_width, active_variables, max_cells;
    uint64_t states, transitions, expanded_terms, table_bytes;
} FrontierStats;

/* Windows x64, cdecl. n=0..31; 1..65535 rows subject to budget and width <=20.
   All caller pointers are host pointers. The five times
   are H2D, kernel (all repeats), D2H, host planning, host wait (milliseconds).
   A call that replaces the plan invalidates any previous prepared token. */
FR_API int frontier_init(const char *pci_bus_id);
FR_API int frontier_batch(int n, int count, const uint32_t *offsets,
                         const uint32_t *positive, const uint32_t *negative, int repeats,
                         uint64_t *out_j, FrontierStats *stats, float times[5]);
/* permutation[offsets[i]+k] is the original zero-based clause number within
   formula i for sorted clause k. Capacity is in uint32 elements. times[5]
   is grouping time, already included in times[3]. sorting_bytes = 12*M + 252. */
FR_API int frontier_components_batch(int n, int f, const uint32_t *offsets,
                                      const uint32_t *pos, const uint32_t *neg, int repeats,
                                      uint64_t *out_j, FrontierStats *stats,
                                      uint32_t *permutation, uint32_t permutation_capacity,
                                      uint64_t *sorting_bytes, float times[6]);
FR_API int frontier_prepare(int n, int count, const uint32_t *offsets,
                           const uint32_t *positive, const uint32_t *negative,
                           uint64_t *token, FrontierStats *stats, float times[5]);
FR_API int frontier_prepared(uint64_t token, int count, int repeats, uint64_t *out_j,
                            float times[5]);
/* Retained device bytes, retained pinned bytes, shared bytes per block,
   current conservative aggregate charge, lifetime peak charge since init. */
FR_API int frontier_memory(uint64_t values[5]);
FR_API const char *frontier_error(void);
FR_API int frontier_close(void);

#ifdef __cplusplus
}
#endif
