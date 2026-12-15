module leases_bad
sig Resource {}
sig Client { holds: set Resource }
pred legal { all c: Client | lone c.holds }
assert UniqueOwners { legal implies all disj a, b: Client | no (a.holds & b.holds) }
run Nonempty { legal and some Client.holds } for 4
check UniqueOwners for 4
