class Solution:
    def suggestedProducts(
        self, products: list[str], searchWord: str
    ) -> list[list[str]]:

        # SAY: I'll sort the products lexicographically
        # so products with common prefixes are grouped together.
        products.sort()

        result = []

        left = 0
        right = len(products) - 1

        # SAY: I'll process each character of the search word
        # and progressively narrow the range of matching products.
        for i in range(len(searchWord)):

            char = searchWord[i]

            # SAY: I'll move the left pointer past products
            # that are too short or don't match this character.
            while left <= right and (
                len(products[left]) <= i
                or products[left][i] != char
            ):
                left += 1

            # SAY: I'll apply the same validation
            # from the right side of the range.
            while left <= right and (
                len(products[right]) <= i
                or products[right][i] != char
            ):
                right -= 1

            # SAY: The remaining range contains matching
            # products in alphabetical order.
            suggestions = []

            # SAY: I'll collect at most three suggestions.
            for j in range(left, min(left + 3, right + 1)):
                suggestions.append(products[j])

            result.append(suggestions)

        return result