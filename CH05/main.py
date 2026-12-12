import time

# ============================================================
# PART 1: Three Classic Hash Table (dict) Use Cases
# ============================================================

# ---- Use Case 1: Lookup Tool (Contact Book) ----

def add_contact(contact_book, name, number):
    contact_book[name] = number


def lookup_contact(contact_book, name):
    if name in contact_book:
        return contact_book[name]
    else:
        return "Not found"


# ---- Use Case 2: Duplicate-Catcher (Voter Check) ----

def check_voter(voted_dict, name):
    if name in voted_dict:
        return "Already voted!"
    else:
        voted_dict[name] = True
        return "Allowed to vote"


# ---- Use Case 3: Cache Simulator (Web Page Cache) ----

def simulate_server_call(url):
    time.sleep(0.01)
    return "Contents of " + url


def get_page(cache, url):
    if url in cache:
        print("HIT:")
        return cache[url]
    else:
        print("MISS:")
        page = simulate_server_call(url)
        cache[url] = page
        return page


# ============================================================
# PART 2: Build Your Own Mini Hash Table
# ============================================================

def simple_hash(key, num_slots):
    total = 0

    for char in key:
        total = total + ord(char)

    return total % num_slots


class MiniHashTable:

    def __init__(self, num_slots):
        self.num_slots = num_slots
        self.slots = [[] for _ in range(num_slots)]
        self.num_items = 0

    def insert(self, key, value):
        index = simple_hash(key, self.num_slots)

        for i in range(len(self.slots[index])):
            if self.slots[index][i][0] == key:
                self.slots[index][i] = (key, value)
                return

        self.slots[index].append((key, value))
        self.num_items = self.num_items + 1

    def get(self, key):
        index = simple_hash(key, self.num_slots)

        for pair in self.slots[index]:
            if pair[0] == key:
                return pair[1]

        return None

    def load_factor(self):
        return self.num_items / self.num_slots


# ============================================================
# PART 3: Load Factor & Hash Quality Investigation
# ============================================================

def bad_hash(key, num_slots):
    return len(key) % num_slots


def investigate_hash_quality(hash_func, keys, num_slots):
    slots = [[] for _ in range(num_slots)]
    collisions = 0

    for key in keys:
        index = hash_func(key, num_slots)

        if len(slots[index]) > 0:
            collisions = collisions + 1

        slots[index].append(key)

    longest_chain = 0

    for chain in slots:
        if len(chain) > longest_chain:
            longest_chain = len(chain)

    return collisions, longest_chain

# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    contact_book = {}
    add_contact(contact_book, "Maggie", "555-1234")
    add_contact(contact_book, "Sam", "555-5678")

    print(lookup_contact(contact_book, "Maggie"))
    print(lookup_contact(contact_book, "NotInBook"))

    voted_dict = {}

    print(check_voter(voted_dict, "Tom"))
    print(check_voter(voted_dict, "Tom"))
    print(check_voter(voted_dict, "Lisa"))

    page_cache = {}

    urls_to_fetch = [
        "http://site.test/home",
        "http://site.test/about",
        "http://site.test/home",
        "http://site.test/contact",
        "http://site.test/home",
    ]

    for url in urls_to_fetch:
        page = get_page(page_cache, url)
        print(page)

    mini_table = MiniHashTable(5)

    mini_table.insert("apple", 10)
    mini_table.insert("avocado", 20)
    mini_table.insert("banana", 30)

    print(mini_table.get("apple"))
    print(mini_table.get("avocado"))
    print(mini_table.get("missing_key"))
    print(mini_table.load_factor())

    sample_keys = [
        "Maggie", "Tom", "Lisa", "Sam", "Ella",
        "Noah", "Ava", "Liam", "Mia", "Ethan",
        "Grace", "Oliver"
    ]

    num_slots = 8

    good_collisions, good_longest = investigate_hash_quality(
        simple_hash, sample_keys, num_slots
    )

    print(good_collisions)
    print(good_longest)

    bad_collisions, bad_longest = investigate_hash_quality(
        bad_hash, sample_keys, num_slots
    )

    print(bad_collisions)
    print(bad_longest)
