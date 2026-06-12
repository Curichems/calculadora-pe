n1=n2=-1
cont="S"
print("calculadora")
while(cont!="n" and cont!="N"):
    n1=n2=-1
    suma=resta=multi=div=pot=0
    opc=0
    n1=float(input("ingrese primer numero: "))
    n2=float(input("ingrese segundo numero: "))
    print("menu de calculadora ")
    print("1. suma")
    print("2. resta")
    print("3. multiplicacion")
    print("4. division")
    print("5. potencia")
    while(opc<1 or opc>5):
        opc=int(input("ingrese opcion: "))
    match opc:
        case 1:
          suma=n1+n2
          print("suma:",suma)
        case 2:
           resta=n1-n2
           print("resta:",resta)
        case 3:
           multi=n1*n2
           print("multiplicacion:",multi)
        case 4:
           div=n1/n2
           print("division:",div)
        case 5:
           pot=n1**n2
           print("potencia:",pot)
    cont=input("desea continuar? S/n: ")
