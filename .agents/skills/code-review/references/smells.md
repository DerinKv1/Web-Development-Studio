# Code-smell baseline

Use these as heuristics, not automatic violations. Repository standards override them.

- **Mysterious name**: a name does not reveal the concept or behavior.
- **Duplicated code**: the same logic shape appears in multiple changed locations.
- **Feature envy**: behavior reaches into another module’s data more than its own.
- **Data clump**: the same fields or parameters repeatedly travel together.
- **Primitive obsession**: a primitive stands in for a domain concept with real rules.
- **Repeated conditionals**: the same type or mode switch recurs across the change.
- **Shotgun surgery**: one logical change requires scattered edits.
- **Divergent change**: one module changes for several unrelated reasons.
- **Speculative generality**: abstraction or extension points serve no current requirement.
- **Message chain**: callers navigate a long object chain they should not know.
- **Middle man**: a module mostly delegates without hiding complexity.
- **Refused inheritance**: an implementation ignores most of the contract it inherits.

Always connect a smell to a concrete maintenance or correctness cost in this diff. Do not report a smell merely because its shape is present.

