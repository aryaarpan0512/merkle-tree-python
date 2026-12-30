from merkle_tree import MerkleTree, hash_transaction, verify_proof

txs = ["Alice pays Bob 5", "Bob pays Carol 2", "Carol pays Dave 1",
       "Dave pays Eve 4", "Eve pays Alice 3"]

tree = MerkleTree(txs)
print("Merkle Root:", tree.root)

print("\n1. Proof for 'Carol pays Dave 1'")
proof = tree.get_proof(2)
for sibling, side in proof:
    print(f"   {side:5} {sibling[:16]}...")
print("   Valid:", verify_proof(hash_transaction(txs[2]), proof, tree.root))

print("\n2. Transaction not in the list")
fake = hash_transaction("Mallory pays Mallory 100")
print("   Valid:", verify_proof(fake, proof, tree.root))

print("\n3. Change one transaction (5 -> 50)")
changed = MerkleTree(["Alice pays Bob 50"] + txs[1:])
print("   Old root:", tree.root[:16])
print("   New root:", changed.root[:16])
print("   Old proof against new root:",
      verify_proof(hash_transaction(txs[2]), proof, changed.root))

print("\n4. Edge cases")
single = MerkleTree(["only one"])
print("   Single: root == leaf hash:", single.root == hash_transaction("only one"))
try:
    MerkleTree([])
except ValueError as e:
    print("   Empty:", e)
