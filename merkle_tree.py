"""Merkle Tree from scratch, using only hashlib for SHA-256."""
import hashlib


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def hash_transaction(tx: str) -> str:
    """Leaf hash: SHA-256 of the transaction text (UTF-8 bytes)."""
    return sha256(tx.encode("utf-8"))


def hash_pair(left: str, right: str) -> str:
    """Parent hash: SHA-256 of the two child digests joined, left first."""
    return sha256(bytes.fromhex(left) + bytes.fromhex(right))


class MerkleTree:
    def __init__(self, transactions: list[str]):
        if not transactions:
            raise ValueError("Cannot build a Merkle Tree from an empty list")

        # levels[0] holds the leaves, levels[-1] holds only the root
        self.levels = [[hash_transaction(tx) for tx in transactions]]

        while len(self.levels[-1]) > 1:
            level = self.levels[-1]
            if len(level) % 2 == 1:          # odd: duplicate the last hash
                level.append(level[-1])
            parents = [hash_pair(level[i], level[i + 1])
                       for i in range(0, len(level), 2)]
            self.levels.append(parents)

    @property
    def root(self) -> str:
        return self.levels[-1][0]

    def get_proof(self, index: int) -> list[tuple[str, str]]:
        """Sibling hashes from leaf to root, each tagged with its side."""
        if not 0 <= index < len(self.levels[0]):
            raise IndexError("Transaction index out of range")

        proof = []
        for level in self.levels[:-1]:
            sibling = index ^ 1              # 0<->1, 2<->3, ...
            side = "left" if sibling < index else "right"
            proof.append((level[sibling], side))
            index //= 2                      # move to the parent
        return proof


def verify_proof(tx_hash: str, proof: list[tuple[str, str]], root: str) -> bool:
    """Recompute the path to the root. The full tree is not needed."""
    current = tx_hash
    for sibling, side in proof:
        if side == "left":
            current = hash_pair(sibling, current)
        else:
            current = hash_pair(current, sibling)
    return current == root
