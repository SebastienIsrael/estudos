class HashTable:
    def __init__(self):
        self.collection = dict()

    def hash(self, string):
        unicode_soma = 0
        for letter in string:
            unicode_soma += ord(letter)

        return unicode_soma
    
    def add(self, key, value):
        key_hash = self.hash(key)
       
        
        if key_hash not in self.collection:
           self.collection |= {key_hash: {}}
           
        self.collection[key_hash] |= {key: value}
    
    def remove(self, key):
        key_hash = self.hash(key)
        
        try:
            del self.collection[key_hash][key]
        except: 
            return

    def lookup(self, key):
        key_hash = self.hash(key)
        try:
            return self.collection[key_hash][key]
        except:
            return
        

    


nome_dev = HashTable()

nome_dev.add('Sebastien', 'Israel')
print(nome_dev.collection)
nome_dev.add('Sbastieen', 'Iniciante')
nome_dev.add('sebastos', 'chess name')
print(nome_dev.collection)
print(nome_dev.remove('sebstos'))
print(nome_dev.collection)
print(HashTable().lookup('golf'))
print(nome_dev.lookup('Sebastien'))