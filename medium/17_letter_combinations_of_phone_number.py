class Solution:

    # Time Complexity: O(4^n * n) where n = len(digits); at most 4^n combinations, each of length n.
    # Space Complexity: O(4^n * n) to store intermediate and final combinations.
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        maps = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz',
        }

        ans = ['']
        for digit in digits:
            letters = maps[digit]
            newAns = []
            for comb in ans:
                for letter in letters:
                    newAns.append(comb + letter)
            ans = newAns

        return ans
