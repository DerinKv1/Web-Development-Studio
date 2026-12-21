# Good and bad tests

## Good

Test observable behavior through the public interface:

```typescript
test("user can checkout with a valid cart", async () => {
  const cart = createCart();
  cart.add(product);
  const result = await checkout(cart, paymentMethod);
  expect(result.status).toBe("confirmed");
});
```

Good tests describe what the caller receives, use an independent expected value, and survive internal refactoring.

## Avoid implementation coupling

```typescript
// Avoid: verifies an internal collaborator rather than the capability.
test("checkout calls payment service", async () => {
  await checkout(cart, payment);
  expect(paymentService.process).toHaveBeenCalled();
});
```

Prefer verification through the public interface:

```typescript
test("a created user can be retrieved", async () => {
  const user = await createUser({ name: "Alice" });
  expect((await getUser(user.id)).name).toBe("Alice");
});
```

## Avoid tautologies

Expected values must not repeat the implementation’s algorithm.

```typescript
// Independent worked result.
expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
```

