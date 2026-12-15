# C++ idiom decisions

| Question | Useful option | Check before changing |
|---|---|---|
| One object owns a resource | RAII wrapper or unique_ptr with the correct deleter | Destruction order, C/library ownership transfer, allocator/DSO boundary |
| Several objects truly share lifetime | shared_ptr, or the existing explicit ownership scheme | Cycles, atomic reference-count cost, destruction thread and real sharing need |
| A function borrows storage | Existing pointer/reference interface, or supported span/string_view | Borrowed lifetime, length units and mutation/invalidation; views do not own data |
| An error is an expected result | Existing error contract, or supported expected/result type | Public ABI, exception policy, caller handling and interoperability |
| A conversion can lose information | Range validation then deliberate conversion | static_cast documents conversion but does not validate range |
| Work owns a thread | Existing worker lifecycle, or supported jthread | Join/stop semantics, blocked calls and shutdown latency; stop is cooperative |
| Several locks are acquired | Existing lock ordering and suitable RAII multi-lock acquisition | scoped_lock does not prevent unrelated lock-order or reentrant deadlocks |

std::array and std::span expose size/shape information but do not make every subscript bounds-checked. Choose checked access or a proved indexing invariant where required. Smart ownership does not fix iterator invalidation or a dangling borrowed view. A constexpr function can still be used at runtime; it is not a blanket absence-of-UB guarantee.
