from PythonLearning.Parent import Calculator


class ChildImpl(Calculator):
    num2 = 200

    def __init__(self):
        Calculator.__init__(self,3,3)

    def getcompletedata(self):
        return self.num2 + self.num + self.summation()


obj = ChildImpl()
print(obj.getcompletedata())




