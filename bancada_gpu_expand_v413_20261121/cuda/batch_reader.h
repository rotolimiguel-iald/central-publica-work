#pragma once
#include <stdint.h>

#ifdef READER_BUILD
#define READER_API __declspec(dllexport)
#else
#define READER_API __declspec(dllimport)
#endif

#ifdef __cplusplus
extern "C" {
#endif

/* Windows x64 ABI v4. n=0..31; 1..65535 rows, subject to memory and work limits.
   Arm 1 returns exact 4*K. Arm 0 is the FP64 diagnostic. All pointers are host pointers. */
READER_API int bench_init(const char *pci_bus_id);
READER_API int bench_batch(int arm, int n, int formula_count, const uint32_t *offsets,
                          const uint32_t *positive_masks, const uint32_t *negative_masks,
                          double beta, int repeat_count, uint64_t *out_j,
                          float timings_ms[5]);
READER_API int bench_close(void);
READER_API const char *bench_error(void);
READER_API uint64_t bench_bytes(void);

#ifdef __cplusplus
}
#endif
