#include <stddef.h>
extern unsigned nondet_uint(void);
extern void __CPROVER_assume(_Bool);
extern void __CPROVER_assert(_Bool, const char *);
static unsigned sum(const unsigned *x, unsigned n) {
    unsigned result = 0;
#ifdef BAD_VARIANT
    for (unsigned i = 0; i + 1 < n; ++i) result += x[i];
#else
    for (unsigned i = 0; i < n; ++i) result += x[i];
#endif
    return result;
}
int main(void) {
    unsigned x[4], n = nondet_uint();
    __CPROVER_assume(n <= 4);
    for (unsigned i = 0; i < 4; ++i) {
        x[i] = nondet_uint();
        __CPROVER_assume(x[i] <= 31);
    }
    unsigned expected = (n > 0 ? x[0] : 0) + (n > 1 ? x[1] : 0)
                      + (n > 2 ? x[2] : 0) + (n > 3 ? x[3] : 0);
    __CPROVER_assert(sum(x, n) == expected, "sum matches independent reference");
    return 0;
}
