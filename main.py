from dataclasses import dataclass, field
from sortedcontainers import SortedSet, SortedKeyList

@dataclass(order=True, unsafe_hash=True)
class Person:
    id: int
    age: int = field(compare=False)
    
class Club: 
    def __init__(self):
        self.__sortedSet = SortedSet()
        self.__sortedKeyList = SortedKeyList(key=lambda p: (p.age, p.id))
    
    def addPerson(self, person: Person):
        if person in self.__sortedSet:
            raise ValueError(f"person with id {person.id} already exists")
        self.__sortedSet.add(person)
        self.__sortedKeyList.add(person)
    
    def getAllSortedId(self) -> list[Person]:
        return list(self.__sortedSet)
    
    def getAllSortedAgeId(self) -> list[Person]:
        return list(self.__sortedKeyList)
    
    def getPersonsByAge(self, minAge: int, maxAge: int) -> list[Person]:
        result = []
        for person in self.__sortedKeyList:
            if person.age < minAge:
                continue
            if person.age > maxAge:
                break
            result.append(person)
        return result

class Dictionary:
    def __init__(self):
        self.__words = {}  
    
    def addWord(self, word: str):
        word_lower = word.lower()
        if word_lower in self.__words:
            return  
        self.__words[word_lower] = word
    
    def getWordsByPrefix(self, prefix: str) -> list[str]:
        prefix_lower = prefix.lower()
        result = []
        for word_lower, original_word in self.__words.items():
            if word_lower.startswith(prefix_lower):
                result.append(original_word)
        return result

if __name__ == "__main__":
    prs1: Person = Person(123, 25)
    prs2: Person = Person(100, 40) 
    prs3: Person = Person(50, 40)
    print(f"prs1 > prs2 is {prs1 > prs2}")
    print(f"{prs3} == Person(50, None) is {prs3 == Person(50, None)}")
    
    club: Club = Club()
    club.addPerson(prs1)
    club.addPerson(prs2)
    club.addPerson(prs3)
    print("sorted by id -> ", club.getAllSortedId())
    print("sorted by age, id -> ", club.getAllSortedAgeId())
    print("persons age 30-45 -> ", club.getPersonsByAge(30, 45))