from datetime import datetime
import pandas as pd


class AppDespesas:

   def __init__(self):
      self._despesas = []

   def adicionar_despesa(self, categoria, valor, data_str=None, descricao=""):
      """Adiciona uma despesa com categoria, valor, data e descrição opcional."""
      if data_str:
         try:
               data = datetime.strptime(data_str, "%d/%m/%Y")
         except ValueError:
               raise ValueError("Data inválida. Use DD/MM/AAAA.")
      else:
         data = datetime.now()

      self._despesas.append({
         "data": data,
         "categoria": categoria.strip().title(),
         "valor": float(valor),
         "descricao": descricao.strip()
      })

   def total_por_categoria(self):
      """Retorna um dicionário com totais por categoria."""
      totais = {}
      for d in self._despesas:
         c = d["categoria"]
         totais[c] = totais.get(c, 0) + d["valor"]
      return totais

   def categoria_maior_gasto(self):
      """Retorna a categoria com maior gasto total."""
      totais = self.total_por_categoria()
      if not totais:
         return None, 0
      cat = max(totais, key=totais.get)
      return cat, totais[cat]

   def listar_despesas_por_periodo(self, inicio, fim):
      """Mostra despesas entre duas datas (inclusive)."""
      try:
         d1 = datetime.strptime(inicio, "%d/%m/%Y")
         d2 = datetime.strptime(fim, "%d/%m/%Y")
      except ValueError:
         print("Datas inválidas. Use DD/MM/AAAA.")
         return

      filtradas = [d for d in self._despesas if d1 <= d["data"] <= d2]
      if not filtradas:
         print("Nenhuma despesa no período.")
         return

      total = 0
      for d in sorted(filtradas, key=lambda x: x["data"]):
         total += d["valor"]
         data_fmt = d["data"].strftime("%d/%m/%Y")
         print(f"{data_fmt} | {d['categoria']} | R$ {d['valor']:.2f} | {d['descricao']}")
      print(f"Total no período: R$ {total:.2f}")

   def relatorio_mensal(self, ano, mes):
      """Gera relatório do mês com totais por categoria."""
      if not self._despesas:
         print("Não há despesas cadastradas.")
         return

      despesas_mes = [
         d for d in self._despesas
         if d["data"].year == ano and d["data"].month == mes
      ]

      if not despesas_mes:
         print("Nenhuma despesa nesse mês.")
         return

      totais = {}
      for d in despesas_mes:
         totais[d["categoria"]] = totais.get(d["categoria"], 0) + d["valor"]

      total_geral = sum(totais.values())
      print(f"Relatório de {mes:02d}/{ano}")
      for c, v in totais.items():
         print(f"{c}: R$ {v:.2f}")
      print(f"Total mensal: R$ {total_geral:.2f}")

   def grafico_texto(self):
      """Mostra gráfico simples em texto com gastos por categoria."""
      totais = self.total_por_categoria()
      if not totais:
         print("Sem dados para exibir gráfico.")
         return

      maior = max(totais.values())
      print("Gastos por categoria (gráfico texto):")
      for cat, val in totais.items():
         barras = "#" * int((val / maior) * 50)
         print(f"{cat:<15} | {barras} R$ {val:.2f}")

   def gerar_csv(self, nome="despesas.csv"):
      """Exporta as despesas para um arquivo CSV."""
      if not self._despesas:
         print("Nenhuma despesa para exportar.")
         return
      df = pd.DataFrame(self._despesas)
      df["data"] = df["data"].dt.strftime("%d/%m/%Y")
      df.to_csv(nome, index=False, encoding="utf-8-sig")
      print(f"Arquivo salvo: {nome}")

   # ------------------- MENU SIMPLES -------------------

   def menu(self):
      MENU = """
1. Adicionar despesa
2. Listar despesas por período
3. Total por categoria
4. Categoria com maior gasto
5. Relatório mensal
6. Gráfico simples em texto
7. Exportar para CSV
8. Sair
"""

      while True:
         opc = input(f"{MENU}Escolha: ").strip()

         if opc == "1":
               try:
                  cat = input("Categoria: ")
                  valor = float(input("Valor: "))
                  data = input("Data (DD/MM/AAAA) ou vazio: ").strip() or None
                  desc = input("Descrição: ")
                  self.adicionar_despesa(cat, valor, data, desc)
                  print("Despesa adicionada.\n")
               except ValueError as e:
                  print(f"Erro: {e}\n")

         elif opc == "2":
               d1 = input("Data inicial (DD/MM/AAAA): ")
               d2 = input("Data final (DD/MM/AAAA): ")
               print()
               self.listar_despesas_por_periodo(d1, d2)
               print()

         elif opc == "3":
               print(self.total_por_categoria(), "\n")

         elif opc == "4":
               cat, val = self.categoria_maior_gasto()
               if cat:
                  print(f"{cat} é a maior categoria: R$ {val:.2f}\n")
               else:
                  print("Não há despesas.\n")

         elif opc == "5":
               ano = int(input("Ano: "))
               mes = int(input("Mês: "))
               print()
               self.relatorio_mensal(ano, mes)
               print()

         elif opc == "6":
               print()
               self.grafico_texto()
               print()

         elif opc == "7":
               self.gerar_csv()
               print()

         elif opc == "8":
               print("Saindo...")
               break

         else:
               print("Opção inválida.\n")


if __name__ == "__main__":
   AppDespesas().menu()
