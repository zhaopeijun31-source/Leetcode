class ListNode: #create a constructor that initializes a node with two fields--its value and a pointer to the next node
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, l1:ListNode, l2:ListNode) ->ListNode:
        #dummy head node
        dummy = ListNode(-1)
        p = dummy
        p1 = l1
        p2 = l2

        while p1 is not None and p2 is not None:
            # compare the two pointer p1 and p2
            # attach the node with the smaller value to the p pointer
            if p1.val > p2.val:
                p.next = p2
                p2 = p2.next
            else:
                p.next = p1
                p1 = p1.next
            # the p pointer keeps moving forward
            p = p.next

        if p1 is not None:
            p.next = p1

        if p2 is not None:
            p.next = p2
        
        return dummy.next

# Build a linked list from user input
def buildList(nums):
    dummy = ListNode(-1)
    p = dummy
    for num in nums:
        p.next = ListNode(num)
        p = p.next
    return dummy.next

# Take input from user
print("Enter list 1 (sorted, space separated): ")
l1_input = list(map(int, input().split()))

print("Enter list 2 (sorted, space separated): ")
l2_input = list(map(int, input().split()))

# Build the lists
l1 = buildList(l1_input)
l2 = buildList(l2_input)

#Run solution
solution = Solution()
result = solution.mergeTwoLists(l1, l2)

# Print result
print("Merged list: ")
while result is not None:
    print(result.val, end =" -> ")
    result = result.next
print("None")




