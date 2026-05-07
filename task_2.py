from avl import AVLTree


def main():
    tree = AVLTree()
    keys = [10, 20, 30, 25, 28, 27, -1]
    for key in keys:
        tree.root = tree.insert(tree.root, key)

    total = tree.sum_all_values(tree.root)
    print(f"Сума всіх значень: {total}")


if __name__ == "__main__":
    main()
