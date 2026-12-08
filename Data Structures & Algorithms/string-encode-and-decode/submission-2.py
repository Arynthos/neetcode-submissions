class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in strs:
            encoded_string = encoded_string + i + "_+=_"
        
        return encoded_string;

    def decode(self, s: str) -> List[str]:
        p = s.split("_+=_")
        p.pop()
        return p;