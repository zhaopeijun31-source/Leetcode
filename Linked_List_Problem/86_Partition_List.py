class ListNode:
    def __init__ (self, val = 0, next = None):
        self.val = val
        self.next = next

class Solution:
    def partition(self, head: ListNode, x: int) -> ListNode:
        # virtual head node for the list containing elements less than x
        dummy1 = ListNode(-1)
        #virtual head node for the list containing elements greater than  or equal x
        dummy2 = ListNode(-1)
        #p1, p2 pointers are responsible for creating the resulting list
        p1, p2 = dummy1, dummy2
        #p is responsible for traversing the original list
        p = head
        while p:
            if p.val >= x:
                p2.next = p
                p2 = p2.next
            else:
                p1.next = p
                p1 = p1.next
            #cannot directly move the p point forward
            #break the next pointer of each node in the original list
            temp = p.next
            p.next = None
            p = temp
        #connect the two lists
        p1.next = dummy2.next

        return dummy1.next
    
    #build a linked list from user input
def buildList(nums):
    dummy = ListNode(-1)
    p = dummy
    for num in nums:
        p.next = ListNode(num)
        p = p.next
    return dummy.next

#Take input from user
print("Enter list: ")
nums = list(map(int, input().split()))
print("Enter x: ")
x = int(input())

#build list
list1 = buildList(nums)

#Run solution
solution = Solution()
result = solution.partition(list1, x)

#Print result
print("Partition list:" )
while result is not None:
    print(result.val, end = "->")
    result = result.next
print("None")

    
