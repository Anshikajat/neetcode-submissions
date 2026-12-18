class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        a = nums1
        b = nums2

        if len(a) > len(b):
            a, b = b, a

        t = len(a) + len(b)
        h = t // 2

        i = 0
        j = len(a)

        while i <= j:
            m = (i + j) // 2
            p = h - m

            al = a[m-1] if m > 0 else float("-inf")
            ar = a[m] if m < len(a) else float("inf")

            bl = b[p-1] if p > 0 else float("-inf")
            br = b[p] if p < len(b) else float("inf")

            if al <= br and bl <= ar:

                if t % 2 == 0:
                    return (max(al, bl) + min(ar, br)) / 2
                else:
                    return min(ar, br)

            elif al > br:
                j = m - 1

            else:
                i = m + 1            

        
  