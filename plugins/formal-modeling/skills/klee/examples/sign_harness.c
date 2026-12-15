#include <klee/klee.h>
static int sign_of(int x) {
#ifdef BAD_VARIANT
    return x <= 0 ? -1 : 1;
#else
    return x < 0 ? -1 : (x > 0 ? 1 : 0);
#endif
}
int main(void) {
    int x;
    klee_make_symbolic(&x, sizeof(x), "x");
    klee_assume(x >= -8);
    klee_assume(x <= 8);
    int result = sign_of(x);
    klee_assert((x < 0 && result == -1) || (x == 0 && result == 0) ||
                (x > 0 && result == 1));
    return 0;
}
