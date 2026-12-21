# Mocking boundaries

Mock or fake true system boundaries: external APIs, nondeterministic time or randomness, remote services, and occasionally databases or filesystems when a realistic local substitute is impractical.

Do not mock internal modules merely to make a test easy. Prefer a test database, in-memory adapter, fake clock, or local filesystem when it provides realistic behavior at acceptable cost.

Inject boundary dependencies instead of constructing them inside domain logic. Give external operations narrow, typed interfaces so each fake has one clear behavior rather than conditional endpoint logic.

