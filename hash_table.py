class HashTable:
    def __init__(self):
        self.collection={}

    def hash(self, string):
        return sum(ord(char) for char in string)

    def add(self, key, value):
        index= self.hash(key)
        if index not in self.collection:
            self.collection[index]={}

        self.collection[index][key]=value
    
    def remove(self, key):
        index=self.hash(key)

        if index in self.collection and key in self.collection[index]:
            del self.collection[index][key]

            if not self.collection[index]:
                del self.collection[index]

    def lookup(self, key):
            index=self.hash(key)
            if index in self.collection and key in self.collection[index]:
                return self.collection[index][key]

            return None        

ht = HashTable()


ht.add("name", "Sinchana")
ht.add("age", 20)
ht.add("course", "AI & ML")


print("Name:", ht.lookup("name"))
print("Age:", ht.lookup("age"))
print("Course:", ht.lookup("course"))


print("City:", ht.lookup("city"))


ht.remove("age")


print("Age after removal:", ht.lookup("age"))


print("Hash Table:", ht.collection)