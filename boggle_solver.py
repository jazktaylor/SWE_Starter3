class Boggle:
    def __init__(self, grid, dictionary):
        self.VALID_MULTI = {"qu", "st", "ie"}
        self.setGrid(grid)
        self.setDictionary(dictionary)
        self.found_words = set()

    def setGrid(self, grid):
        self.grid = [[cell.lower() for cell in row] for row in grid]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0]) if self.rows > 0 else 0

    def setDictionary(self, dictionary):
      # Tokenize valid words into board-compatible chunks
      self.dictionary_tokens = set()
      self.prefix_tokens = set()

      for word in dictionary:
        word_lower = word.lower()
        tokenized = self._tokenize_word(word_lower)

        # Skip words that cannot be tokenized
        if not tokenized:
            continue

        # Skip words with fewer than 3 tokens
        if len(tokenized) < 3:
            continue

        # Only accept words that fully reconstruct the original string
        if "".join(tokenized) != word_lower:
            continue

        # Add tokenized word to dictionary
        self.dictionary_tokens.add(tuple(tokenized))

        # Add all prefixes for DFS pruning
        for i in range(1, len(tokenized)+1):
            self.prefix_tokens.add(tuple(tokenized[:i]))

    def _tokenize_word(self, word):
      """
      Tokenize a word into valid board tokens.
      Handles multi-letter tokens like 'qu', 'st', 'ie'.
      Always treats these multi-letter tokens as a single token.
      """
      i = 0
      tokens = []
      while i < len(word):

        # Try 2-letter token first
        if i + 1 < len(word):
            two = word[i:i+2]
            if two in self.VALID_MULTI:
                tokens.append(two)
                i += 2
                continue
        # Fallback to single letter
        tokens.append(word[i])
        i += 1
      return tokens

    def getSolution(self):
        self.found_words.clear()
        for i in range(self.rows):
            for j in range(self.cols):
                self._dfs(i, j, [], set())
        return sorted("".join(tokens) for tokens in self.found_words)

    def _dfs(self, row, col, path, visited):
        if (row < 0 or row >= self.rows or
            col < 0 or col >= self.cols or
            (row, col) in visited):
            return

        letter = self.grid[row][col]
        new_path = path + [letter]
        path_tuple = tuple(new_path)

        if path_tuple not in self.prefix_tokens:
            return

        if len(path_tuple) >= 3 and path_tuple in self.dictionary_tokens:
            self.found_words.add(path_tuple)

        visited.add((row, col))

        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx != 0 or dy != 0:
                    self._dfs(row + dx, col + dy, new_path, visited)

        visited.remove((row, col))

#add method to make all letters lower case
#this will make it easier for the dictionary to compare everything 

#use hash to compare words 


def main():
    grid = [["T", "W", "Y", "R"], ["E", "N", "P", "H"],["G", "Z", "Qu", "R"],["O", "N", "T", "A"]]
    dictionary = ["art", "ego", "gent", "get", "net", "new", "newt", "prat", "pry", "qua", "quart", "quartz", "rat", "tar", "tarp", "ten", "went", "wet", "arty", "rhr", "not", "quar"]
    
    mygame = Boggle(grid, dictionary)
    print(mygame.getSolution())

if __name__ == "__main__":
    main()
