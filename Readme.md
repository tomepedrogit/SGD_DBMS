Manual de utilizador:
Com o manual de utilizador o pretendido, é explicar ao utilizador para que serve cada aplicação usada no contexto deste projeto.
Nesta secção são explicados para que servem os programas e algumas das suas funcionalidades, posteriormente no Manual de Instalação são explicados os procedimentos onde serão utilizadas estas funcionalidades.
PGAdmin:
O PGAdmin é uma interface gráfica do PostgresSQL.
Ainda que se possam fazer grande parte dos comandos que são feitos no PGAdmin no Command Prompt, este programa é mais “user friendly”.
Criar Base de Dados (Database): O PGAdmin tem uma função para criar bases de dados, onde se define um nome para a base de dados, e uma password. 
A Query Tool é um ambiente que permite o utilizador executar comandos SQL, e ver o output.
Na Query Tool temos o painel de edição SQL, que no fundo é o Workspace onde se escreve os comandos SQL.
Na mesma Query Tool para executar os comandos SQL temos um “botão” para dar Run que tem o formato padrão.
Neste caso a Query Tool será utilizada para correr o script já fornecido para criar as tabelas.
Do lado esquerdo do do PGAdmin após criar já ter a base de dados temos toda uma seleção de abas todas com diferentes funcionalidades, neste caso só é usado a “Schemas”, onde depois se encontram as “Tables” e dentro das mesmas as respetivas colunas.
É possível ver o conteúdo dessas tabelas usando comandos SQL, ou, carregando no icon da tabela em si e carregar em “View/Edit Data”, onde podemos escolher ver todo o conteúdo, as primeiras 100 colunas as últimas 100, ou de maneira filtrada.

Python:
O Python é uma das linguagens de programação mais utilizadas no mundo.
Neste projeto o Python foi utilizado para criar as “Queries”, e para inserir os nas bases de dados. 
Como o script do código utilizado de python é fornecido não será necessário saber praticamente nada sobre o mesmo, basta copiar e colar os scripts, correr os programas e terá todos os dados dentro da base de dados, e as queries a funcionar. 
No máximo o que será necessário fazer para que estes scripts funcionem é instalar alguns módulos para o Python que no fundo são extensões que podem ser importadas para o nosso programa contendo elas um conjunto de funções que incluímos no nosso programa.
Assumindo que tem o Python pelo menos 3.8 instalado, deve vir com algo chamado “pip” que permite instalar os módulos. Mas no manual de instalação está explicado como instalar estes.

Postman:
O Postman é uma plataforma API para construir e usar API’s. 
Instruções:
Para executar determinada query é preciso realizar a instalação à priori. Depois é necessário abrir o postman e importar o ficheiro JSON, que vai devolver um folder com os comandos. Para os executar basta cicar neste e inserir os dados pretendidos e após isso fazer send. Tudo isto enquanto estamos conectados à base de dados, como é obvio, correndo o ficheiro Python demo_trabalho.


Manual de instalação:
Aqui o pretendido é explicar como importar todos os dados, e executar todos os scripts de corretamente.
PGAdmin:
Aceda ao PGAdmine crie uma nova base de dados denominada por “Trabalho”, já que foi o que o nome que utilizamos. Para tal deve clicar sobre o servidor de base de dados e selecionar “Create”-> “Database”.  Deve inserir o nome da base dados “Trabalho” e gravar.
De forma a criar as tabelas na base de dados podemos utilizar o “Query Tool”. Deve copiar o Script fornecido e executá-lo para ter as tabelas criadas.
Novamente, é possível ir pela aba “Schemas” para ver as tabelas criadas, mas neste momento ainda não contêm nenhum dado.
Python:
No python deve instalar os módulos deve abrir o Command Prompt (CMD), e escrever o seguinte:
	pip install psycopg2 
	pip install Flask
	pip install Pandas
	pip install logging
Após executar estes módulos, quando executar os scripts de Python não deve haver problema.
Para executar os scripts de Python, basta copiar e colar no seu IDE, ou abrir diretamente.
O script testes faz a inserção na base de dados e o ficheiro demo_api corre a conexão à base de dados.

Postman:
Instalado o postman, tem de criar o seu environments, e fazer Import do Scripts (.json).
A partir daqui pode fazer update, upload, e tirar dados.


