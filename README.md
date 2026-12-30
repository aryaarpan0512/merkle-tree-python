# Merkle Tree in Python

A Merkle Tree built from scratch. Only `hashlib` is used, for SHA-256.

## Run
Needs Python 3.9 or newer.

```bash
python3 demo.py
```

## How it works
1. Each transaction is encoded as UTF-8 and hashed with SHA-256 (the leaves).
2. Adjacent hashes are joined as raw bytes, left then right, and hashed again.
3. This repeats until one hash remains: the Merkle Root.

## Diagram (5 transactions)
```mermaid
graph BT
  n0_0["Alice pays Bob 5<br/>66ed59eb"]
  n0_1["Bob pays Carol 2<br/>3cc29ff5"]
  n0_2["Carol pays Dave 1<br/>277349c0"]
  n0_3["Dave pays Eve 4<br/>113c6105"]
  n0_4["Eve pays Alice 3<br/>54d2f672"]
  n0_5["L0_5<br/>54d2f672<br/>(copy)"]
  n1_0["L1_0<br/>562980c5"]
  n1_1["L1_1<br/>60172ca1"]
  n1_2["L1_2<br/>d176361c"]
  n1_3["L1_3<br/>d176361c<br/>(copy)"]
  n2_0["L2_0<br/>8cf95005"]
  n2_1["L2_1<br/>552e0a65"]
  n3_0["Root<br/>f842d975"]
  n0_0 --> n1_0
  n0_1 --> n1_0
  n0_2 --> n1_1
  n0_3 --> n1_1
  n0_4 --> n1_2
  n0_5 --> n1_2
  n1_0 --> n2_0
  n1_1 --> n2_0
  n1_2 --> n2_1
  n1_3 --> n2_1
  n2_0 --> n3_0
  n2_1 --> n3_0
```

## Edge cases
| Case | Behaviour |
|---|---|
| Odd number of nodes | The last hash at that level is duplicated |
| Single transaction | The root is that transaction's hash |
| Empty list | Raises `ValueError` |

## Merkle Proof
A proof is the sibling hash at each level, plus whether it sits left or right. `verify_proof` combines the transaction hash with each sibling and compares the result with the root. It needs about log2(n) hashes and never rebuilds the tree.

## Demo output
```
Merkle Root: f842d9756696bd13deb8b1e16ff14a81e08e6dd79d79efbf5797119713b2fa83

1. Proof for 'Carol pays Dave 1'
   right 113c6105b1e51537...
   left  562980c58a638659...
   right 552e0a6577873453...
   Valid: True

2. Transaction not in the list
   Valid: False

3. Change one transaction (5 -> 50)
   Old root: f842d9756696bd13
   New root: 4a8492da61140528
   Old proof against new root: False

4. Edge cases
   Single: root == leaf hash: True
   Empty: Cannot build a Merkle Tree from an empty list
```

## What the experiments show
- Changing one transaction changes its leaf hash, so every hash above it, including the root, changes.
- A transaction outside the list produces a different computed root, so verification fails.

## Limitations
- Duplicating the last hash means `[a, b, c]` and `[a, b, c, c]` give the same root. A real system should also check the transaction count or reject such duplicates.
- Leaves and internal nodes are hashed the same way. Adding a different prefix byte to each would stop one being passed off as the other.
