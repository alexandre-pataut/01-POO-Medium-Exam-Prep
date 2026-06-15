import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from animals import Animal, Dog, Cat, Bird, Kennel
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "animals.py not found in rendu/")
class TestAnimalKingdom(unittest.TestCase):

    def test_animal_is_abstract(self):
        with self.assertRaises(TypeError):
            Animal("x", 1)

    def test_dog_speak(self):
        d = Dog("Rex", 3)
        result = d.speak()
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)

    def test_cat_speak(self):
        result = Cat("Mimi", 2).speak()
        self.assertIsInstance(result, str)

    def test_bird_speak(self):
        result = Bird("Tweety", 1).speak()
        self.assertIsInstance(result, str)

    def test_dog_move(self):
        result = Dog("Rex", 3).move()
        self.assertIsInstance(result, str)

    def test_describe(self):
        d = Dog("Rex", 3)
        desc = d.describe()
        self.assertIn("Rex", desc)
        self.assertIn("3", desc)

    def test_repr(self):
        d = Dog("Rex", 3)
        self.assertIn("Rex", repr(d))

    def test_kennel_add_len(self):
        k = Kennel()
        k.add(Dog("Rex", 3))
        k.add(Cat("Mimi", 2))
        self.assertEqual(len(k), 2)

    def test_kennel_feed_all(self):
        k = Kennel()
        k.add(Dog("Rex", 3))
        k.add(Cat("Mimi", 2))
        results = k.feed_all()
        self.assertEqual(len(results), 2)
        for r in results:
            self.assertIsInstance(r, str)

    def test_kennel_remove(self):
        k = Kennel()
        k.add(Dog("Rex", 3))
        k.remove("Rex")
        self.assertEqual(len(k), 0)

    def test_kennel_remove_not_found(self):
        k = Kennel()
        with self.assertRaises(ValueError):
            k.remove("Ghost")

    def test_kennel_iter(self):
        k = Kennel()
        k.add(Dog("Rex", 3))
        k.add(Bird("Tweety", 1))
        animals = list(k)
        self.assertEqual(len(animals), 2)


if __name__ == "__main__":
    unittest.main()
