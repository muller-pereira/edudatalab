<div align="center">

# 📊 EduData Lab

### Ciência de Dados aplicada à Educação

Transformando dados educacionais em conhecimento para apoiar professores, gestores e pesquisadores.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-black?logo=pandas)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

# 🎯 Missão

O **EduData Lab** é um laboratório independente dedicado ao desenvolvimento de pesquisas, ferramentas computacionais e recursos educacionais abertos utilizando **Ciência de Dados**, **Inteligência Artificial** e **Learning Analytics** para melhorar a qualidade da Educação Básica.

Nosso objetivo é desenvolver soluções abertas que auxiliem professores, gestores escolares e pesquisadores na tomada de decisões baseada em evidências.

---

# 🌎 Visão

Ser uma referência nacional em Ciência de Dados aplicada à Educação, produzindo pesquisas, softwares e recursos educacionais de acesso aberto.

---

# 🧭 Linhas de Pesquisa

## 📊 Learning Analytics

Análise de dados educacionais para compreender o processo de aprendizagem.

Exemplos:

- desempenho escolar
- frequência
- participação
- indicadores educacionais
- evolução da aprendizagem

---

## 🤖 Inteligência Artificial na Educação

Desenvolvimento de ferramentas baseadas em IA para apoiar professores.

Exemplos:

- geração automática de atividades
- correção inteligente
- feedback personalizado
- recomendação de intervenções

---

## 📈 Machine Learning Educacional

Aplicação de algoritmos para:

- previsão de reprovação
- previsão de evasão
- identificação de alunos em risco
- recomendação de estratégias pedagógicas

---

## 🧮 Educação Matemática

Desenvolvimento de soluções tecnológicas para o ensino de Matemática.

Exemplos:

- análise de descritores
- acompanhamento da BNCC
- recursos didáticos digitais
- dashboards para professores

---

## 💻 Software Educacional

Desenvolvimento de aplicações para uso em escolas.

---

# 🚀 Projetos

| Pasta | Conteúdo atual |
| --- | --- |
| [EduAnalytics](edu-analytics/) | Aplicativo Streamlit que importa arquivos CSV ou Excel (`.xlsx`), exibe indicadores de notas e frequência e sinaliza estudantes em situação de atenção. |
| [Education Datasets](education-datasets/) | Estrutura para organizar bases públicas ou simuladas, com um modelo de dicionário de dados. |
| [Articles](articles/) | Planejamento de produções acadêmicas e modelo de artigo em LaTeX. |

School Dashboard, Student Risk Prediction e Math Learning Analytics fazem parte do planejamento do laboratório.

---

# ▶️ Como rodar o EduAnalytics

Com o Python instalado, execute no terminal:

```bash
git clone https://github.com/muller-pereira/edudatalab.git
cd edudatalab/edu-analytics
python -m pip install -r requirements.txt
python -m streamlit run app/app.py
```

Se já tiver clonado o repositório, entre na pasta `edu-analytics/` e execute os dois comandos com `python`.

Na tela do aplicativo, importe o [CSV de exemplo](edu-analytics/data/exemplo_notas.csv) ou um arquivo com as colunas `estudante`, `nota` e `frequencia`.

---

# 🛠 Tecnologias

- Python
- Pandas
- NumPy
- Scikit-Learn
- Plotly
- Streamlit
- SQL
- Power BI
- Git
- GitHub

---

# 📂 Estrutura do repositório

```text
edudatalab/
├── articles/
│   ├── article-01/
│   └── templates/
├── edu-analytics/
│   ├── app/
│   ├── data/
│   ├── src/
│   └── tests/
└── education-datasets/
    ├── datasets/
    ├── metadata/
    ├── notebooks/
    └── scripts/
```

---

# 📚 Publicações

Em desenvolvimento.

Os artigos científicos desenvolvidos pelo laboratório serão disponibilizados neste repositório sempre que possível.

---

# 🤝 Colaboração

Contribuições são bem-vindas.

Se você é pesquisador, professor ou estudante interessado em Ciência de Dados aplicada à Educação, fique à vontade para abrir uma *Issue* ou enviar um *Pull Request*.

---

# 📖 Licença

Este projeto está licenciado sob a licença MIT.

---

# 👨‍🏫 Autor

**Müller Pereira**

Professor de Matemática

Pesquisador em Ciência de Dados aplicada à Educação

📧 Em construção

🌐 GitHub: https://github.com/muller-pereira

---
