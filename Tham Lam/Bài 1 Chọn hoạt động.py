"""
Bài toán
Có n hoạt động (start, end).
Chọn nhiều hoạt động nhất sao cho không chồng nhau.
"""
a=[(1,3), (2,5), (4,6), (6,8)]
a=sorted(a,key=lambda x:x[1])
print(a)
dem=0
last=-1     
for s,e in a:
    if s>=last:
        last=e
        dem+=1
print(dem)