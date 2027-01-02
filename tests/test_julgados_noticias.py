"""Testes da fonte de PAS fora da listagem: notícias do resultado (gov.br/cvm) e extratos de
sessão de julgamento do SEI. HTML sintético, sem rede, sem nomes reais."""
import hashlib
import json
import os
import sys
import tempfile
import unittest
import urllib.parse

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import julgados_noticias as jn  # noqa: E402

G = "https://www.gov.br/cvm/pt-br/assuntos/noticias"
N1 = "19957.000111/2025-11"
N2 = "19957.000222/2024-22"
N_ANTIGO = "19957.008807/2021-52"


def busca(itens):
    lis = "".join(
        '<li>\n<div class="conteudo">\n<div class="subtitulo-noticia">%s</div>\n'
        '<h2 class="titulo"> <a href="%s">%s</a></h2>\n'
        '<span class="data"> %s</span></div></li>' % i for i in itens)
    return "<html><ul>%s</ul><a href='?b_start:int=30'>2</a></html>" % lis


def artigo(url, sub, titulo, publicado, corpo):
    return ('<html><head><meta property="og:url" content="%s" /></head><body>'
            '<p class="nitfSubtitle">%s</p><h1 class="documentFirstHeading">%s</h1>'
            '<span class="documentPublished"><span>Publicado em</span>'
            '<span class="value">%s 16h10</span></span>'
            '<div id="parent-fieldname-text">%s</div>'
            '<div id="viewlet-below-content"><a href="%s/anexos/2020/alheio.pdf">alheio</a></div>'
            '</body></html>' % (url, sub, titulo, publicado, corpo, G))


def lista_json(itens, total=None):
    """Resposta do endereço de dados do site novo (desde 2026-12-10): (sub, url, título, effective)."""
    return json.dumps({"items_total": len(itens) if total is None else total, "items": [
        {"@id": u, "@type": "News Item", "subtitle": s, "title": t, "effective": e} for s, u, t, e in itens]})


def artigo_novo(url, sub, titulo, publicado, corpo):
    return ('<!doctype html><html><head><meta data-react-helmet="true" property="og:url" content="%s"/></head><body>'
            '<nav><a href="/cvm/pt-br/assuntos/noticias">Notícias</a></nav><main>'
            '<div id="page-document" class="ui container view-wrapper newsitem-view">'
            '<div class="documentSubtitle">%s</div><h1 class="documentFirstHeading">%s</h1>'
            '<span><span>Publicado em %s 16:53</span></span>%s</div></main>'
            '<footer id="footer"><a href="/cvm/pt-br/assuntos/noticias/anexos/2020/alheio.pdf">alheio</a></footer>'
            '<script>window.__data={"x":"PAS CVM 19957.000999/2025-99"}</script></body></html>'
            % (url, sub, titulo, publicado, corpo))


def linha_sei(id_doc, protocolo, serie, data_pub, resumo):
    return ('<tr class="infraTrClara"><td><input type="checkbox"/></td><td>%s</td><td>%s</td>'
            '<td>Diário Eletrônico da CVM</td><td>%s</td><td>GCP</td><td>x</td>'
            '<td><a href="controlador_publicacoes.php?acao=publicacao_visualizar&amp;id_documento=%s'
            '&amp;id_orgao_publicacao=0">%s</a></td></tr>'
            % (protocolo, serie, data_pub, id_doc, resumo))


class LeituraTest(unittest.TestCase):
    def test_busca_e_filtro_de_resultado(self):
        h = busca([("ATIVIDADE SANCIONADORA", G + "/2025/cvm-multa-ex-diretor", "CVM multa ex-diretor",
                    "08/07/2025"),
                   ("AGENDA", G + "/2025/sessao-de-julgamento-em-8-7", "Sessão de Julgamento em 8/7",
                    "07/07/2025"),
                   ("ATIVIDADE SANCIONADORA", G + "/2025/inicia", "CVM inicia julgamento de processo",
                    "01/07/2025"),
                   ("ATIVIDADE SANCIONADORA", G + "/2025/tc", "CVM rejeita Termo de Compromisso",
                    "01/07/2025"),
                   ("JULGAMENTO", G + "/2022/absolve", "CVM absolve acusados", "01/02/2022")])
        itens = jn.ler_busca(h)
        self.assertEqual(len(itens), 5)
        self.assertEqual(itens[0]["data"], "2025-07-08")
        self.assertEqual([i["url"] for i in itens if jn.e_resultado(i)],
                         [G + "/2025/cvm-multa-ex-diretor", G + "/2022/absolve"])
        self.assertEqual(jn.proximo_inicio(h, 0), 30)

    def test_artigo_com_nups_e_pecas(self):
        corpo = ('<p>O Colegiado julgou o PAS CVM %s e o PAS CVM %s.</p>'
                 '<a href="%s/anexos/2025/20250708-pas-cvm-19957-000111-2025-11-voto.pdf">voto</a>'
                 '<a href="%s/anexos/2025/20250707_PAS_CVM_19957_000222_2024_22_relatorio.pdf">'
                 'relatório</a>'
                 '<a href="%s/anexos/2025/manifestacao.pdf">manifestação de voto</a>'
                 % (N1, N2, G, G, G))
        a = jn.ler_artigo(artigo(G + "/2025/x", "ATIVIDADE SANCIONADORA", "CVM multa",
                                 "08/07/2025", corpo))
        self.assertEqual(a["url"], G + "/2025/x")
        self.assertEqual(a["data"], "2025-07-08")
        self.assertEqual(a["nups"], [N1, N2])
        self.assertEqual(len(a["pecas"]), 3)  # o PDF fora do corpo da notícia não entra
        por = jn.pecas_por_nup(a)
        self.assertEqual([r for _, r in por[N1]], ["voto", "manifestação de voto"])
        self.assertEqual([r for _, r in por[N2]], ["relatório", "manifestação de voto"])

    def test_busca_do_site_novo(self):
        j = lista_json([("ATIVIDADE SANCIONADORA", G + "/2026/multa", " CVM multa  acusado ",
                         "2026-12-30T01:10:00+00:00"),  # 29/12, 22h10 em São Paulo
                        ("AGENDA", G + "/2026/sessao", "Sessão de Julgamento em 30/12", "2026-12-29T12:26:23+00:00"),
                        (None, G + "/2026/sem-rotulo", "CVM divulga", None)], total=70)
        itens = jn.ler_busca(j)
        self.assertEqual(itens[0], {"sub": "ATIVIDADE SANCIONADORA", "url": G + "/2026/multa",
                                    "titulo": "CVM multa acusado", "data": "2026-12-29"})
        self.assertEqual((itens[2]["sub"], itens[2]["data"]), ("", None))
        self.assertEqual([i["url"] for i in itens if jn.e_resultado(i)], [G + "/2026/multa"])
        self.assertEqual(jn.proximo_inicio(j, 0), 3)
        self.assertEqual(jn.proximo_inicio(j, 66), 69)
        self.assertIsNone(jn.proximo_inicio(j, 67))
        self.assertIsNone(jn.proximo_inicio(lista_json([], total=70), 60))  # página vazia não entra em laço

    def test_pagina_de_manutencao_nao_tem_noticia(self):
        h = "<!DOCTYPE html><html><title>Estamos em manutenção</title></html>"
        self.assertEqual(jn.ler_busca(h), [])
        self.assertIsNone(jn.proximo_inicio(h, 0))

    def test_endereco_da_busca_cobre_os_dois_dias_inteiros(self):
        u = urllib.parse.urlsplit(jn.url_busca("01/07/2026", "31/12/2026", 100))
        q = urllib.parse.parse_qs(u.query)
        self.assertEqual(u.scheme + "://" + u.netloc + u.path, jn.URL_BUSCA)
        self.assertEqual(q["effective.query"], ["2026-07-01T00:00:00-03:00", "2026-12-31T23:59:59-03:00"])
        self.assertEqual((q["effective.range"], q["SearchableText"], q["b_start"]), (["min:max"], ["julgamento"], ["100"]))
        self.assertEqual(sorted(q["metadata_fields"]), ["effective", "subtitle"])

    def test_artigo_do_site_novo(self):
        corpo = ('<p>PAS CVM %s: Fulana Auditores Independentes.</p><p>PAS CVM %s</p>'
                 '<p>1. O PAS CVM %s foi instaurado. Veja mais: '
                 '<a href="/cvm/pt-br/assuntos/noticias/anexos/2026/20261228-pas-cvm-19957-000111-2025-11-relatorio.pdf/@@display-file/file" target="_blank">relatório</a></p>'
                 '<p>2. O PAS CVM %s foi instaurado. Veja mais: '
                 '<a href="%s/2026/20261229-pas-cvm-19957-000222-2024-22-voto.pdf/@@display-file/file">voto</a>'
                 '<a href="/cvm/pt-br/centrais-de-conteudo/relatorio-de-atividade.pdf/@@display-file/file">outro</a> '
                 'A íntegra da manifestação de voto consta temporariamente como documentação pendente.</p>'
                 % (N1, N2, N1, N2, G))
        a = jn.ler_artigo(artigo_novo(G + "/2026/x", "ATIVIDADE SANCIONADORA", "CVM multa", "31/12/2026", corpo))
        self.assertEqual((a["url"], a["sub"], a["titulo"], a["data"]),
                         (G + "/2026/x", "ATIVIDADE SANCIONADORA", "CVM multa", "2026-12-31"))
        self.assertEqual(a["nups"], [N1, N2])  # o do <script> fica de fora
        rel = G + "/anexos/2026/20261228-pas-cvm-19957-000111-2025-11-relatorio.pdf"
        voto = G + "/2026/20261229-pas-cvm-19957-000222-2024-22-voto.pdf"
        self.assertEqual(a["pecas"], [(rel, "relatório"), (voto, "voto")])
        self.assertEqual(jn.pecas_por_nup(a), {N1: [(rel, "relatório")], N2: [(voto, "voto")]})
        self.assertEqual(a["pendentes"], [N2])

    def test_endereco_com_servidor_interno_na_frente(self):
        # há página em que o og:url sai como http://10.0.0.1:3000https://www.gov.br/...
        a = jn.ler_artigo(artigo_novo("http://10.0.0.1:3000" + G + "/2026/x", "JULGAMENTO", "CVM multa", "31/12/2026", ""))
        self.assertEqual(a["url"], G + "/2026/x")

    def test_documentacao_pendente_sem_processo_antes_vale_para_todos(self):
        corpo = "<p>O voto consta como documentação pendente.</p><p>PAS CVM %s e PAS CVM %s</p>" % (N1, N2)
        a = jn.ler_artigo(artigo_novo(G + "/2026/x", "JULGAMENTO", "CVM multa", "31/12/2026", corpo))
        self.assertEqual(a["pendentes"], [N1, N2])

    def test_numero_curto_no_nome_do_pdf(self):
        a = {"nups": [N_ANTIGO, N1], "pecas": [(G + "/anexos/2022/SEI_19957_08807_2021_52.pdf",
                                                "voto")]}
        self.assertEqual(list(jn.pecas_por_nup(a)[N_ANTIGO]), a["pecas"])
        self.assertEqual(jn.pecas_por_nup(a)[N1], [])

    def test_busca_do_sei(self):
        h = "<table>%s%s</table>" % (
            linha_sei("3000001", "2800001", "Extrato de Sessão de Julgamento 700", "17/09/2025",
                      "PAS CVM nº %s - Apurar a responsabilidade por infração. Multa." % N1),
            linha_sei("3000002", "2800002", "Extrato de Sessão de Julgamento 701", "18/09/2025",
                      "PAS CVM nº %s - Advertência." % N2))
        rs = jn.ler_busca_sei(h)
        self.assertEqual([r["id_documento"] for r in rs], ["3000001", "3000002"])
        self.assertEqual(rs[0]["data_pub"], "2025-09-17")
        self.assertEqual(rs[0]["nups"], [N1])
        self.assertIn("id_documento=3000001", rs[0]["url"])


class IndiceTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.pasta = self.dir.name

    def tearDown(self):
        self.dir.cleanup()

    def gravar(self, nome, texto, cod="utf-8"):
        with open(os.path.join(self.pasta, nome), "w", encoding=cod) as f:
            f.write(texto)

    def test_carregar_e_indice_por_nup(self):
        u1, u2 = G + "/2025/cvm-multa", G + "/2025/sessao-de-julgamento-em-3-11"
        self.gravar("busca-0000.html", busca([
            ("ATIVIDADE SANCIONADORA", u1, "CVM multa acusados", "08/07/2025"),
            ("AGENDA", u2, "Sessão de Julgamento em 3/11", "30/10/2026")]))
        corpo = ('<p>PAS CVM %s</p><a href="%s/anexos/2025/20250708-pas-cvm-19957-000111-2025-11'
                 '-voto.pdf">voto</a>' % (N1, G))
        self.gravar(jn.nome_artigo(u1), artigo(u1, "ATIVIDADE SANCIONADORA", "CVM multa acusados",
                                               "08/07/2025", corpo))
        os.makedirs(os.path.join(self.pasta, "sei"))
        self.gravar(os.path.join("sei", "o0.html"), "<table>%s%s</table>" % (
            linha_sei("3000001", "2800001", "Extrato de Sessão de Julgamento 700", "17/09/2025",
                      "PAS CVM nº %s - Multa." % N1),
            linha_sei("3000002", "2800002", "Extrato de Sessão de Julgamento 701", "18/09/2025",
                      "PAS CVM nº %s - Advertência." % N2)), cod="latin-1")
        fonte = jn.carregar(self.pasta, os.path.join(self.pasta, "sei"))
        self.assertEqual(fonte["faltam"], [])  # a pauta não precisa de artigo
        idx = jn.indice(fonte)
        self.assertEqual(sorted(idx), [N1, N2])
        self.assertEqual(idx[N1]["noticia"], u1)
        self.assertEqual(idx[N1]["data"], "2025-07-08")
        self.assertEqual(idx[N1]["data_fonte"], "noticia")
        self.assertEqual(len(idx[N1]["pecas"]), 1)
        self.assertEqual(idx[N1]["extratos"][0]["data_pub"], "2025-09-17")
        self.assertEqual(idx[N2]["noticia"], "")
        self.assertEqual(idx[N2]["data"], "2025-09-18")
        self.assertEqual(idx[N2]["data_fonte"], "extrato")

    def test_pendencia_e_data_vem_da_noticia_mais_recente(self):
        def art(slug, data, pendentes):
            return {"url": G + slug, "titulo": "CVM multa", "data": data, "nups": [N1], "pecas": [], "pendentes": pendentes}
        for velha, nova in (([N1], []), ([], [N1])):
            e = jn.indice({"extratos": [], "noticias": [art("/a", "2026-08-25", velha), art("/b", "2026-12-31", nova)]})[N1]
            self.assertEqual((e["pendente"], e["ultima_noticia"]), (bool(nova), "2026-12-31"))

    def test_pecas_de_duas_noticias_do_mesmo_nup(self):
        rel = (G + "/anexos/2022/20220131_PAS_CVM_19957_000111_2025_11_relatorio.pdf", "relatório")
        voto = (G + "/anexos/2022/20220201_PAS_CVM_19957_000111_2025_11_voto.pdf", "voto")
        fonte = {"extratos": [], "noticias": [
            {"url": G + "/2022/sessao", "titulo": "Sessão de Julgamento da CVM em 1/2",
             "data": "2022-02-01", "nups": [N1], "pecas": [rel]},
            {"url": G + "/2022/caso", "titulo": "CVM adverte acusados", "data": "2022-02-01",
             "nups": [N1], "pecas": [voto]}]}
        e = jn.indice(fonte)[N1]
        self.assertEqual(e["noticia"], G + "/2022/caso")
        self.assertEqual(e["outras_noticias"], [G + "/2022/sessao"])
        self.assertEqual(e["pecas"], [voto, rel])

    def test_artigo_que_falta_fica_listado(self):
        u1 = G + "/2025/cvm-multa"
        self.gravar("busca-0000.html", busca([("JULGAMENTO", u1, "CVM multa", "08/07/2025")]))
        fonte = jn.carregar(self.pasta, os.path.join(self.pasta, "sei"))
        self.assertEqual(fonte["faltam"], [u1])
        self.assertEqual(jn.nome_artigo(u1), "artigo-%s.html" % hashlib.md5(
            u1.encode()).hexdigest()[:8])


class BaixarTest(unittest.TestCase):
    def test_baixa_so_o_que_falta(self):
        u1 = G + "/2025/cvm-multa"

        class Cli:
            n = 0
            gets, posts = [], []

            def get(self, url):
                self.gets.append(url)
                if url.startswith(jn.URL_BUSCA):
                    b = lista_json([("JULGAMENTO", u1, "CVM multa", "2025-07-08T18:00:00+00:00")])
                else:
                    b = artigo(u1, "JULGAMENTO", "CVM multa", "08/07/2025", "<p>%s</p>" % N1)
                return b.encode("utf-8"), {"content-type": "text/html; charset=utf-8"}, url

            def post(self, url, campos):
                self.posts.append(dict(campos))
                linhas = linha_sei("3000001", "2800001", "Extrato de Sessão de Julgamento 700",
                                   "17/09/2025", "PAS CVM nº %s" % N1) \
                    if campos["hdnInicio"] == "0" else ""
                return ("<table>%s</table>" % linhas).encode("latin-1"), {}, url

        with tempfile.TemporaryDirectory() as d:
            sei = os.path.join(d, "sei")
            cli = Cli()
            jn.baixar(d, sei, cli, "01/06/2025", "30/10/2026", maximo=20)
            self.assertEqual(len(cli.posts), 1)
            self.assertEqual(cli.posts[0]["selSerie"], "919")
            idx = jn.indice(jn.carregar(d, sei))
            self.assertEqual(idx[N1]["noticia"], u1)
            self.assertTrue(os.path.exists(os.path.join(d, "busca-0000.json")))
            n = len(cli.gets)
            jn.baixar(d, sei, cli, "01/06/2025", "30/10/2026", maximo=20, refazer_busca=False)
            self.assertEqual(len(cli.gets), n)  # tudo no cache: nenhuma requisição nova
            self.assertEqual(len(cli.posts), 1)


if __name__ == "__main__":
    unittest.main()
