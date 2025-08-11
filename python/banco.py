# CAIXA ELETRÔNICO
import os
import time

op = 1

while True:
    os.system('cls')
    print("\n\tBANCO DO BRASIL\n\t     menu\n==============================")
    user = input("\n\tUser: ").strip().upper()
    senha = int(input("\tSenha: "))

    if user != "RONYEL" or senha <= 99999:
        print("AVISO: Os dados estão inválidos!")
        time.sleep(2)
        os.system('cls')
    else:
        os.system('cls')
        break

saldo = float(input("Digite o SALDO de sua conta:\nR$"))

while op != 0:
    resp = ""
    os.system('cls')
    print("\n\tBANCO DO BRASIL\n==============================")
    print(f"\nOLÁ {user.upper()}!\tSALDO: R${saldo}\n")
    op = int(input("[1] Ver Saldo\n[2] Fazer Saque\n[3] Fazer Depósito\n[0] Sair\n"))
    
    if op == 1:
        os.system('cls') 
        print(f"SALDO: R${saldo}")
        for i in range(5):
            print(".")
            time.sleep(1)

    elif op == 2:
        os.system('cls')
        transf = float(input("Digite o valor do SAQUE\nR$"))
        while resp != "S" and resp != "N":
            resp = input("\nCONFIRMA TRANSFERÊNCIA? [S/N] ").upper()
            if resp != "S" and resp != "N":
                print("OPERAÇÃO INVÁLIDA!")
                time.sleep(2)
            elif resp == "S":
                if saldo < transf:
                    print("SALDO INSUFICIENTE!")
                    time.sleep(2)
                else:
                    saldo -= transf
                    print("OPERAÇÃO CONCLUÍDA!")
                    time.sleep(2)
            else:
                print("OPERAÇÃO CANCELADA!")
                time.sleep(2)
                    
    elif op == 3:
        os.system('cls')
        transf = float(input("Digite o valor do DEPÓSITO\nR$"))
        while resp != "S" and resp != "N":
            resp = input("\nCONFIRMA TRANSFERÊNCIA? [S/N] ").upper()
            if resp != "S" and resp != "N":
                print("OPERAÇÃO INVÁLIDA!")
                time.sleep(2)
            elif resp == "S":
                saldo += transf
                print("OPERAÇÃO CONCLUÍDA!")
                time.sleep(2)
            else:
                print("OPERAÇÃO CANCELADA!")
                time.sleep(2)

    elif op == 0:
        os.system('cls')
        print("\n\nOBRIGADO, VOLTE SEMPRE!")
        
    else:
        os.system('cls')
        print("OPERAÇÃO INVÁLIDA!")
        time.sleep(2)