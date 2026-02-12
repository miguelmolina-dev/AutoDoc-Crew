class CodeSplitter:
    def __init__(self, chunk_size=3000, chunk_overlap=200):
        """
        chunk_size: Max characters per piece (7B models handle ~3k-4k well).
        chunk_overlap: Keeps context between chunks so the AI doesn't lose the plot.
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split_code(self, code):
        """
        Splits code into smaller pieces if it exceeds the chunk_size.
        """
        if len(code) <= self.chunk_size:
            return [code]

        chunks = []
        start = 0
        
        while start < len(code):
            end = start + self.chunk_size
            chunk = code[start:end]
            chunks.append(chunk)
            
            # Move the start pointer forward, but subtract overlap
            start += (self.chunk_size - self.chunk_overlap)
            
        return chunks