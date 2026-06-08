from Tree import Tree


def main():
    tree = Tree()

    tree.inserir(50)
    tree.inserir(30)
    tree.inserir(70)
    tree.inserir(20)
    tree.inserir(40)
    tree.inserir(60)
    tree.inserir(80)

    print("Pós-ordem: ", end="")
    tree.travessia_pos_order()

    print("Em-ordem:  ", end="")
    tree.travessia_in_order()


if __name__ == "__main__":
    main()
