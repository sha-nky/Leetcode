class Solution:
    def secondHighest(self, s: str) -> int:
        # dig = [int(i) for i in s if i.isdigit()]
        
        # if dig:
        #     largest = dig[0]
        #     secondLargest = -1
        #     for i in dig:
        #         if i > largest:
        #             secondLargest = largest
        #             largest = i
        #         elif largest>i>secondLargest:
        #             secondLargest = i
        #     return secondLargest
        # return -1


        highest = False

        for d in "9876543210":
            if d in s:
                if highest:
                    return int(d)
                highest = True
            
        return -1
