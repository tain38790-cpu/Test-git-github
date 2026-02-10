# Nguyễn Thành Tài
# MSSV: 52500294 

#Khai báo thư viện với tên viết tắt np là numpy
import numpy as np 
#np.random.randint tạo ma trận với số nguyên ngẫu nhiên

# Ma trận A , 10x10, giá trị 1-100
A=np.random.randint(1,101,(10,10)) 

# Ma trận B, 2x10, giá trị 1-20
B=np.random.randint(1,21,(2,10))

# Ma trận C, 10x2, giá trị 1-20
C=np.random.randint(1,21,(10,2))
print("\n Ma trận A (10x10):\n",A)
print("\n Ma trận B(2x10):\n",B)
print("\n Ma trận C(10x2):\n",C)  

#câu a)
#trong numpy, A.T là ma trận chuyển vị A, np.dot là nhân 2 ma trận 
result_a=A+A.T+np.dot(C,B)+np.dot(B.T,C.T) 
print("\n a) Kết quả của (A+A^T+CxB+B^TxC^T):\n ", result_a)

# câu b)

#để chính xác về số trong toán học thì chuyển kiểu dữ liệu số nguyên sang số thập phân
A=A.astype(float) 

#tạo biến có ma trận số không có kích thước 10x10 như ma trận A
result_b=np.zeros((10,10))  

#phần tử i duyệt trong khoảng 1,10
for i in range(1,11): 
    
    #đặt div là biến của số bị chia 
    div=i+9   
    
    #np.linalg.matrix_power là hàm tính lũy thừa của ma trận vuông
    exp=np.linalg.matrix_power(A/div,i)  
    
    # gán giá trị lại cho ma trận số không(cộng dồn)
    result_b=result_b+exp  

print("\n b) Kết quả của biểu thức trên:\n",result_b)

# câu c)

# tạo list rỗng  
result_c = []  

# lấy từng hàng của ma trận A
for row in A: 
    
    # cho x duyệt từng phần tử của hàng
    for x in row: 
        
        # kiểm tra phần tử của hàng có phải là số lẻ (chia 2 dư 1) 
        if x % 2 == 1: 
            
            # nếu thỏa , phần tử số lẻ đó được thêm vào cuối véc tơ rỗng đã tạo  
            result_c.append(int(x)) 

# Chuyển biến (list) sang véc tơ (NumPy) dạng 1 chiều
result_c = np.array(result_c)

print(" \n c) Véc tơ các số lẻ trong ma trận A:\n", result_c)

#câu d)

# tạo list rỗng  
result_d = []  

 # duyệt từng hàng
for row in A: 
    
    # duyệt từng phần tử
    for x in row:  
        
        # Nếu x>1 , trả về tham số True 
        if x > 1:
            is_prime = True
            
            # cho i chạy từ 2 đến căn x để kiểm tra số nguyên tố
            for i in range(2, int(x**0.5) + 1): 
                
                # Nếu x có ước số nào khác ngoài 1 và chính nó
                if x % i == 0:
                    
                    # Trả về tham số False và dừng vòng lặp
                    is_prime = False 
                    break
            if is_prime:  # nếu thỏa thì is_prime = True
                result_d.append(int(x))  

result_d = np.array(result_d)  # Chuyển list thành véc tơ (NumPy) dạng 1 chiều.
print("\n d) Véc tơ các số nguyên tố trong ma trận A :\n", result_d)

#câu e)

# Tạo hàm tự định nghĩa số nguyên tố
def prime(n):
    if n < 2: # số nguyên tố lớn hơn 1
        return False
    for i in range(2, int(n ** 0.5) + 1): # kiểm tra còn chia được số nào nữa không 
        if n % i == 0: # nếu có thì trả về tham số False
            return False 
    return True

prime_counts = [] # lưu số lượng số nguyên tố từng hàng 
primes_in_rows = [] # lưu danh sách số nguyên tố của từng hàng

for row in A: # Đếm số nguyên tố từng hàng 
    count = 0 # mỗi lần hàng mới thì reset lại số đếm  
    primes_in_row = [] # lưu danh sách số nguyên tố vào chính hàng đó
    for x in row:
        x_int = int(x)  # đảm bảo phần tử x là kiểu int của python => tránh gây lỗi hiển thị dtype 
        if prime(x_int):
            count += 1
            primes_in_row.append(x_int)  
    prime_counts.append(count)  # số nguyên tố hàng i
    primes_in_rows.append(primes_in_row) # danh sách số nguyên tố ở hàng i 

max_count = max(prime_counts) # Tìm số lượng số nguyên tố tối đa (dùng hàm max)

# In các hàng có số nguyên tố tối đa
print("\n e) Các hàng có số nguyên tố tối đa (số lượng =", max_count, "):\n")
for i in range(len(A)): #duyệt tất cả các hàng 
    if prime_counts[i] == max_count:  #chọn hàng có số lượng bằng max_count (là tối đa)
        row_list = [int(x) for x in A[i]]  # đảm bảo hàng chứa số nguyên tố không hiển thị dtype khi xuất ra
        print("Hàng", i+1, ":", row_list)
        print("  --> Các số nguyên tố trong hàng này:", primes_in_rows[i], "\n") 

#câu f)

#setup giá trị ban đầu =0 , nếu tìm được thì cập nhật lại
max_length = 0 
rows_with_longest = [] 

# hàm for enumerate biến 1 list thành các cặp(index,value)
for i, row in enumerate(A):
    current = 0 #số lượng phần tử lẻ liên tiếp đang đếm trong hàng hiện tại
    current_seq = [] #danh sách số lẻ liên tiếp hiện tại
    longest_seq = [] #chuỗi số lẻ liên tiếp dài nhất của chính hàng này, không phải toàn ma trận
    
    for x in row:
        x = int(x) # tránh hiện dtype
        if x % 2 != 0: # kiểm tra số lẻ
            current += 1 # tăng độ dài chuỗi 
            current_seq.append(x) # thêm vào chuỗi hiện tại 
            
            if current > len(longest_seq): # nếu chuỗi hiện tại lớn hơn chuỗi dài nhất trước thì cập nhật lại 
                longest_seq = current_seq.copy() # dùng hàm .copy tạo một bản sao để tránh 2 biến bị trùng dữ liệu khi được cập nhật.
        
        else:
            current = 0 # gặp số chẵn thì reset lại
            current_seq = [] # vì là số lẻ liên tiếp nên khi gặp số chẵn chuỗi lẻ bị đứt , bắt đầu lại
    
    if len(longest_seq) > max_length: # cập nhật lại giá trị biến max_length
        max_length = len(longest_seq)
        rows_with_longest = [(i, longest_seq)]
    
    elif len(longest_seq) == max_length: #nếu độ dài lớn nhất thì thêm vào danh sách chuỗi lẻ liên tiếp dài nhất
        rows_with_longest.append((i, longest_seq))  

print(f"\n f) Các hàng có dãy số lẻ liên tiếp dài nhất (độ dài = {max_length}):\n") 

for i, seq in rows_with_longest: # duyệt số hàng và chuỗi số lẻ dài nhất hàng đó.
    print("Hàng", i+1, ":", [int(x) for x in A[i]]) #chuyển sang int tránh hiện lỗi dtype. 
    print(" -->Chuỗi số lẻ dài nhất:", seq)   