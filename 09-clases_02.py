class operasbas:
    n1=0
    n2=0
    res=0
    def sumar(self):
        self.res=self.n1+self.n2
        return self.res


    def pedirNumeros(self):
        self.n1=int(input("n1: "))
        self.n2=int(input("n2: "))
        # print("la suma es: ",self.sumar(self.n1,self.n2)

    def main():
        obj=operasbas()
        obj.pedirNumeros()
        print("la suma es: ",obj.sumar())

    if __name__=="__main__":
        main()


