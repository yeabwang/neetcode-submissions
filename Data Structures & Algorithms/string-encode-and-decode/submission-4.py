class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) > 0:
            return "\n".join(strs)
        else:
            return "emp"
    def decode(self, s: str) -> List[str]:
        if s != "emp":
            return [x for x in s.split("\n")]
        else:
            return []