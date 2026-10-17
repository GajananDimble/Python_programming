import tensorflow as tf

tensor1 = tf.constant([10,20,30])
tensor2 = tf.constant([1,2,3])

addition = tf.add(tensor1,tensor2)
print("Addition is :",addition) # 11,22,33

Substraction = tf.subtract(tensor1,tensor2)
print("Substraction is :",Substraction) # 9,18,27

Multiplication = tf.multiply(tensor1,tensor2)
print("Multiplication is :",Multiplication) # 10,40,90

Division = tf.divide(tensor1,tensor2)
print("Division is :",Division) # 10.0,10.0,10.0

square = tf.square(tensor1)
print("Square is :",square) # 100,400,900

sum = tf.reduce_sum(tensor1)
print("Reduced sum:",sum) # 60

mean = tf.reduce_mean(tensor1)
print("Mean is :",mean) # 20