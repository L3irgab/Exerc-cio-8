from TreeNode import TreeNode


class Tree:
    def __init__(self):
        self.raiz = None

    # ── utilidades ─────────────────────────────────────────────────────────

    def _altura(self, no):
        if no is None:
            return 0
        return no.altura

    def _atualizar_altura(self, no):
        no.altura = 1 + max(self._altura(no.filho_esquerdo),
                            self._altura(no.filho_direito))

    def _fator_balanceamento(self, no):
        if no is None:
            return 0
        return self._altura(no.filho_esquerdo) - self._altura(no.filho_direito)

    # ── rotações ───────────────────────────────────────────────────────────

    def _rotacao_direita(self, y):
        x = y.filho_esquerdo
        T2 = x.filho_direito

        x.filho_direito = y
        y.filho_esquerdo = T2

        self._atualizar_altura(y)
        self._atualizar_altura(x)
        return x

    def _rotacao_esquerda(self, x):
        y = x.filho_direito
        T2 = y.filho_esquerdo

        y.filho_esquerdo = x
        x.filho_direito = T2

        self._atualizar_altura(x)
        self._atualizar_altura(y)
        return y

    def _rotacao_esquerda_direita(self, no):
        no.filho_esquerdo = self._rotacao_esquerda(no.filho_esquerdo)
        return self._rotacao_direita(no)

    def _rotacao_direita_esquerda(self, no):
        no.filho_direito = self._rotacao_direita(no.filho_direito)
        return self._rotacao_esquerda(no)

    # ── balanceamento ──────────────────────────────────────────────────────

    def _balancear(self, no):
        self._atualizar_altura(no)
        fb = self._fator_balanceamento(no)

        # Caso esquerda-esquerda
        if fb > 1 and self._fator_balanceamento(no.filho_esquerdo) >= 0:
            return self._rotacao_direita(no)

        # Caso esquerda-direita
        if fb > 1 and self._fator_balanceamento(no.filho_esquerdo) < 0:
            return self._rotacao_esquerda_direita(no)

        # Caso direita-direita
        if fb < -1 and self._fator_balanceamento(no.filho_direito) <= 0:
            return self._rotacao_esquerda(no)

        # Caso direita-esquerda
        if fb < -1 and self._fator_balanceamento(no.filho_direito) > 0:
            return self._rotacao_direita_esquerda(no)

        return no

    # ── inserção ───────────────────────────────────────────────────────────

    def _inserir(self, no, valor):
        if no is None:
            return TreeNode(valor)

        if valor < no.dado:
            no.filho_esquerdo = self._inserir(no.filho_esquerdo, valor)
        elif valor > no.dado:
            no.filho_direito = self._inserir(no.filho_direito, valor)
        else:
            return no  # valor duplicado

        return self._balancear(no)

    def inserir(self, valor):
        self.raiz = self._inserir(self.raiz, valor)

    # ── travessias ─────────────────────────────────────────────────────────

    def _pos_order(self, no):
        if no is None:
            return
        self._pos_order(no.filho_esquerdo)
        self._pos_order(no.filho_direito)
        print(f"{no.dado}, ", end="")

    def travessia_pos_order(self):
        self._pos_order(self.raiz)
        print()

    def _in_order(self, no):
        if no is None:
            return
        self._in_order(no.filho_esquerdo)
        print(f"{no.dado}, ", end="")
        self._in_order(no.filho_direito)

    def travessia_in_order(self):
        self._in_order(self.raiz)
        print()
