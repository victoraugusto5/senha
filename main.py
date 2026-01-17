import random
leters ="!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
n_caracter = int(input("Escreva o numero de caracteres que deseja para sua senha"))
senha = ""
for i in range(n_caracter):
    senha += random.choice(leters)
print("Aqui esta sua senha")
print(senha)
