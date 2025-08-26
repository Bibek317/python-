import numpy as np

print("Hello, World!")
print()

rand_matrix = np.random.randint(1,100,(5,5))
print(rand_matrix,"\n")

#Rowise max element 
print(f"The max number in row 1 is {rand_matrix[0].max()}\n") 

#Column wise max element 
print (f"and column wise max num is {rand_matrix[:,0].max()}\n")

#Column wise max element 
print(f"Each column max element  {rand_matrix.max(axis=0)}\n")

#each Row max element 
print(f"Each row wise max element {rand_matrix.max(axis =1)}\n")

#replacing all evem number with -1
#print(np.where(rand_matrix %2 ==0,-1,rand_matrix))
rand_matrix_copy = rand_matrix.copy()
rand_matrix_copy[rand_matrix_copy % 2 == 0] = -1
print(rand_matrix_copy,"\n")

#Replacing all Greater number of rand matrix is 50 with 999
copy_matrix = rand_matrix.copy()
copy_matrix[copy_matrix > 50] = 999
print (copy_matrix,"\n")

#now for negative number 
neg_matrix = np.random.randint(-20,20,(6))
neg_matrix[neg_matrix < 0] = 0
print(neg_matrix,"\n")

#replacing multiple of 3 with -3
mul_3 = np.arange(1,21)
mul_3[mul_3 % 3 == 0] = -3
print(mul_3,"\n")

#Now going for mean 
arr_mean = np.random.randint(1,100,(10,)) 
mean_arr = arr_mean.mean()
print(f"Making it look like binary array (numbers> mean)=> {np.where(arr_mean > mean_arr, 1,0)}")
print()
# Now going for Chess board 
chess_board = np.random.randint(0,2,(8,8))
print(chess_board)
print()

# now going to create matrix using fromfunction() function 
matrix = np.fromfunction(lambda i,j : i*j,(5,5),dtype = int )
print(matrix)
print()

#Now going again for Chess board pattern 
chess_board = np.fromfunction(lambda i,j : (i+j)%2,(8,8),dtype=int)
print(chess_board)
print()

#now going for diagonal matrix
diagonal_matrix = np.fromfunction(lambda i,j: (i == j).astype(int)*4,(5,5) ,dtype=int)
print(diagonal_matrix)
print()

#now going for upper tringular
tringular_mat = np.fromfunction(lambda i,j:(j>i).astype(int),(5,5),dtype=int)
print(tringular_mat)
print()

# now going for circle mask
circle_mask = np.fromfunction(lambda i,j:((i-4)**2 + (j-4)**2 <=16).astype(int),(9,9),dtype=int)
print(circle_mask)