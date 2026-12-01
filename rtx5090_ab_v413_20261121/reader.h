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

/* All status functions return zero on success. Only PCI 0000:81:00.0. */
READER_API int bench_init(const char *pci_bus_id);

/* Host pointers. Bit i denotes variable i; one mask pair per clause.
   m is the number of clauses. Both masks may be null when m is zero.
   0 <= n <= 32. Outputs are written only on success. Timing includes all
   reduction kernels on our stream; host setup and transfers are excluded. */
READER_API int bench_eval(int arm, int n, int m, const uint32_t *positive_masks,
                          const uint32_t *negative_masks, double beta,
                          uint64_t *j, float *kernel_ms);

READER_API int bench_close(void);
/* Last status error on this calling thread. Do not free the string. */
READER_API const char *bench_error(void);
/* Sum of requested bytes in the reader's live cudaMalloc allocations. */
READER_API uint64_t bench_bytes(void);

#ifdef __cplusplus
}
#endif
