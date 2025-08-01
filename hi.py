class A:
    def hi(self):
        print('A')

class B(A):
    def hi(self):
        print('B')
        super(A, self).hi()

class C(B):
    def hi(self):
        print('C')
        super(B, self).hi()


c = C()
c.hi()

b= B()
b.hi()
