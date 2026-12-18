class StockSpanner:

    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:
        count = 0

        i = len(self.stack) - 1
        while i >= 0 and self.stack[i] <= price:
            count += 1
            i -= 1
        
        self.stack.append(price)
            
        return count + 1
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)