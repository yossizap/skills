module leases
sig Resource {}
sig Client { holds: set Resource }
pred legal { all r: Resource | lone holds.r }
assert UniqueOwners { legal implies all disj a, b: Client | no (a.holds & b.holds) }
run Nonempty { legal and some Client.holds } for 4
check UniqueOwners for 4
