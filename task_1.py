from avl import AVLTree


def main():
    tree = AVLTree()
    keys = [10, 20, 30, 25, 28, 27, -1]
    for key in keys:
        tree.root = tree.insert(tree.root, key)

    minimum_key = tree.find_minimum()
    print(f"Найменший ключ: {minimum_key}")


if __name__ == "__main__":
    main()
