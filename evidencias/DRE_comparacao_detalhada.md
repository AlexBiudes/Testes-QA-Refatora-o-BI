# Relatório Detalhado de Validação de QA — DRE

Este relatório apresenta a validação cruzada entre os valores exibidos na UI do portal e os dados brutos consultados no BigQuery (tabela `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`).

## 🏢 1. Configuração: CONSOLIDADO (Grupo Haikar)

| Conta / Rubrica | Mês | Valor na UI | Valor no BQ | Status |
|---|---|---|---|---|
| Receita Bruta | 2026-01 | 77.841.348,02 | 77,841,348.02 | 🟢 Ok |
| Receita Bruta | 2026-02 | 70.664.083,90 | 70,664,083.90 | 🟢 Ok |
| Receita Bruta | 2026-03 | 81.357.780,47 | 81,357,780.47 | 🟢 Ok |
| Receita Bruta | 2026-04 | 81.209.457,05 | 81,209,457.05 | 🟢 Ok |
| Receita Bruta | 2026-05 | 83.030.658,25 | 83,030,658.25 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-01 | (648.557,41) | -648,557.41 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-02 | (2.928.320,97) | -2,928,320.97 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-03 | (596.892,83) | -596,892.83 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-04 | (1.441.910,75) | -1,441,910.75 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-05 | (2.362.246,04) | -2,362,246.04 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-01 | (1.220.022,80) | -1,220,022.80 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-02 | (1.045.912,48) | -1,045,912.48 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-03 | (1.221.226,81) | -1,221,226.81 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-04 | (1.362.236,94) | -1,362,236.94 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-05 | (1.112.305,64) | -1,112,305.64 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-01 | 75.972.767,81 | 75,972,767.81 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-02 | 66.689.850,45 | 66,689,850.45 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-03 | 79.539.660,83 | 79,539,660.83 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-04 | 78.405.309,36 | 78,405,309.36 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-05 | 79.556.106,57 | 79,556,106.57 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-01 | 66.651.663,03 | -66,651,663.03 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-02 | 59.203.710,69 | -59,203,710.69 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-03 | 69.664.130,11 | -69,664,130.11 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-04 | 66.125.931,40 | -66,125,931.40 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-05 | 71.441.513,32 | -71,441,513.32 | 🟢 Ok |
| MARGEM BRUTA | 2026-01 | 9.321.104,78 | 9,321,104.78 | 🟢 Ok |
| MARGEM BRUTA | 2026-02 | 7.486.139,76 | 7,486,139.76 | 🟢 Ok |
| MARGEM BRUTA | 2026-03 | 9.875.530,72 | 9,875,530.72 | 🟢 Ok |
| MARGEM BRUTA | 2026-04 | 12.279.377,96 | 12,279,377.96 | 🟢 Ok |
| MARGEM BRUTA | 2026-05 | 8.114.593,25 | 8,114,593.25 | 🟢 Ok |
| (-) Despesas Gerais | 2026-01 | 579.513,80 | -6,140,920.77 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (579,513.80) em vez de Despesas Gerais (-6,140,920.77) |
| (-) Despesas Gerais | 2026-02 | 559.505,36 | -6,059,750.94 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (559,505.36) em vez de Despesas Gerais (-6,059,750.94) |
| (-) Despesas Gerais | 2026-03 | 691.805,61 | -7,141,526.98 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (691,805.61) em vez de Despesas Gerais (-7,141,526.98) |
| (-) Despesas Gerais | 2026-04 | 690.167,70 | -6,928,064.89 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (690,167.70) em vez de Despesas Gerais (-6,928,064.89) |
| (-) Despesas Gerais | 2026-05 | 700.189,83 | -6,751,879.56 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (700,189.83) em vez de Despesas Gerais (-6,751,879.56) |
| Despesas Comerciais | 2026-01 | 2.179.015,80 | -2,179,015.80 | 🟢 Ok |
| Despesas Comerciais | 2026-02 | 1.556.895,36 | -1,556,895.36 | 🟢 Ok |
| Despesas Comerciais | 2026-03 | 2.480.267,31 | -2,480,267.31 | 🟢 Ok |
| Despesas Comerciais | 2026-04 | 2.428.398,98 | -2,428,398.98 | 🟢 Ok |
| Despesas Comerciais | 2026-05 | 2.306.363,33 | -2,306,363.33 | 🟢 Ok |
| Salários e Ordenados | 2026-01 | 1.446.918,66 | -1,446,918.66 | 🟢 Ok |
| Salários e Ordenados | 2026-02 | 1.804.402,27 | -1,804,402.27 | 🟢 Ok |
| Salários e Ordenados | 2026-03 | 1.727.346,56 | -1,727,346.56 | 🟢 Ok |
| Salários e Ordenados | 2026-04 | 1.687.368,86 | -1,687,368.86 | 🟢 Ok |
| Salários e Ordenados | 2026-05 | 1.707.119,67 | -1,707,119.67 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-01 | 279.725,94 | -279,725.94 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-02 | 254.668,34 | -254,668.34 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-03 | 293.732,06 | -293,732.06 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-04 | 288.139,13 | -288,139.13 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-05 | 280.009,23 | -280,009.23 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-01 | 571.247,77 | -571,247.77 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-02 | 621.172,11 | -621,172.11 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-03 | 632.990,97 | -632,990.97 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-04 | 605.282,29 | -605,282.29 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-05 | 681.991,72 | -681,991.72 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-01 | 273.062,79 | -273,062.79 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-02 | 441.689,03 | -441,689.03 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-03 | 376.969,35 | -376,969.35 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-04 | 386.312,14 | -386,312.14 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-05 | 381.550,12 | -381,550.12 | 🟢 Ok |
| Despesas Administrativas | 2026-01 | 1.132.677,98 | -1,132,677.98 | 🟢 Ok |
| Despesas Administrativas | 2026-02 | 1.033.847,98 | -1,033,847.98 | 🟢 Ok |
| Despesas Administrativas | 2026-03 | 1.273.723,73 | -1,273,723.73 | 🟢 Ok |
| Despesas Administrativas | 2026-04 | 1.168.884,04 | -1,168,884.04 | 🟢 Ok |
| Despesas Administrativas | 2026-05 | 1.078.334,53 | -1,078,334.53 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-01 | 2.776.852,46 | 2,776,852.46 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-02 | 1.031.296,14 | 1,031,296.14 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-03 | 2.345.098,46 | 2,345,098.46 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-04 | 4.968.452,38 | 4,968,452.38 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-05 | 976.343,84 | 976,343.84 | 🟢 Ok |
| Outras Receitas | 2026-01 | 758.383,10 | 758,383.10 | 🟢 Ok |
| Outras Receitas | 2026-02 | 1.058.234,35 | 1,058,234.35 | 🟢 Ok |
| Outras Receitas | 2026-03 | 986.281,27 | 986,281.27 | 🟢 Ok |
| Outras Receitas | 2026-04 | 900.017,55 | 900,017.55 | 🟢 Ok |
| Outras Receitas | 2026-05 | 716.059,22 | 716,059.22 | 🟢 Ok |
| Outras Despesas | 2026-01 | 178.869,30 | -178,869.30 | 🟢 Ok |
| Outras Despesas | 2026-02 | 498.728,99 | -498,728.99 | 🟢 Ok |
| Outras Despesas | 2026-03 | 294.475,66 | -294,475.66 | 🟢 Ok |
| Outras Despesas | 2026-04 | 209.849,85 | -209,849.85 | 🟢 Ok |
| Outras Despesas | 2026-05 | 15.869,39 | -15,869.39 | 🟢 Ok |

## 🚗 2. Configuração: HAIKAR VEICULOS LTDA (Consolidado da Empresa)

| Conta / Rubrica | Mês | Valor na UI | Valor no BQ | Status |
|---|---|---|---|---|
| Receita Bruta | 2026-01 | 55.601.299,87 | 55,601,299.87 | 🟢 Ok |
| Receita Bruta | 2026-02 | 49.516.954,88 | 49,516,954.88 | 🟢 Ok |
| Receita Bruta | 2026-03 | 59.736.881,75 | 59,736,881.75 | 🟢 Ok |
| Receita Bruta | 2026-04 | 56.444.864,88 | 56,444,864.88 | 🟢 Ok |
| Receita Bruta | 2026-05 | 61.232.766,00 | 61,232,766.00 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-01 | (562.364,37) | -562,364.37 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-02 | (2.040.304,64) | -2,040,304.64 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-03 | (338.741,76) | -338,741.76 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-04 | (1.139.457,42) | -1,139,457.42 | 🟢 Ok |
| (-) Deduções da Receita Bruta | 2026-05 | (2.172.013,03) | -2,172,013.03 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-01 | (878.071,22) | -878,071.22 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-02 | (773.302,16) | -773,302.16 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-03 | (884.697,63) | -884,697.63 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-04 | (896.796,52) | -896,796.52 | 🟢 Ok |
| (-) Impostos Incidentes s/ Receita | 2026-05 | (853.912,44) | -853,912.44 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-01 | 54.160.864,28 | 54,160,864.28 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-02 | 46.703.348,08 | 46,703,348.08 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-03 | 58.513.442,36 | 58,513,442.36 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-04 | 54.408.610,94 | 54,408,610.94 | 🟢 Ok |
| RECEITA LÍQUIDA | 2026-05 | 58.206.840,53 | 58,206,840.53 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-01 | 49.916.597,62 | -49,916,597.62 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-02 | 43.111.076,64 | -43,111,076.64 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-03 | 53.727.183,26 | -53,727,183.26 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-04 | 50.214.868,81 | -50,214,868.81 | 🟢 Ok |
| (-) Custos dos Produtos Vendidos | 2026-05 | 54.145.272,78 | -54,145,272.78 | 🟢 Ok |
| MARGEM BRUTA | 2026-01 | 4.244.266,66 | 4,244,266.66 | 🟢 Ok |
| MARGEM BRUTA | 2026-02 | 3.592.271,44 | 3,592,271.44 | 🟢 Ok |
| MARGEM BRUTA | 2026-03 | 4.786.259,10 | 4,786,259.10 | 🟢 Ok |
| MARGEM BRUTA | 2026-04 | 4.193.742,13 | 4,193,742.13 | 🟢 Ok |
| MARGEM BRUTA | 2026-05 | 4.061.567,75 | 4,061,567.75 | 🟢 Ok |
| (-) Despesas Gerais | 2026-01 | 504.094,20 | -3,594,354.76 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (504,094.20) em vez de Despesas Gerais (-3,594,354.76) |
| (-) Despesas Gerais | 2026-02 | 476.715,47 | -3,617,358.14 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (476,715.47) em vez de Despesas Gerais (-3,617,358.14) |
| (-) Despesas Gerais | 2026-03 | 600.073,72 | -4,018,173.62 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (600,073.72) em vez de Despesas Gerais (-4,018,173.62) |
| (-) Despesas Gerais | 2026-04 | 600.792,77 | -4,245,594.64 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (600,792.77) em vez de Despesas Gerais (-4,245,594.64) |
| (-) Despesas Gerais | 2026-05 | 635.221,79 | -4,113,300.04 | 🔴 BUG: Exibindo Líquido de Outras Receitas/Despesas (635,221.79) em vez de Despesas Gerais (-4,113,300.04) |
| Despesas Comerciais | 2026-01 | 1.228.271,19 | -1,228,271.19 | 🟢 Ok |
| Despesas Comerciais | 2026-02 | 993.886,25 | -993,886.25 | 🟢 Ok |
| Despesas Comerciais | 2026-03 | 1.295.165,55 | -1,295,165.55 | 🟢 Ok |
| Despesas Comerciais | 2026-04 | 1.505.185,79 | -1,505,185.79 | 🟢 Ok |
| Despesas Comerciais | 2026-05 | 1.422.047,63 | -1,422,047.63 | 🟢 Ok |
| Salários e Ordenados | 2026-01 | 853.457,63 | -853,457.63 | 🟢 Ok |
| Salários e Ordenados | 2026-02 | 1.084.907,21 | -1,084,907.21 | 🟢 Ok |
| Salários e Ordenados | 2026-03 | 1.020.961,09 | -1,020,961.09 | 🟢 Ok |
| Salários e Ordenados | 2026-04 | 1.030.634,24 | -1,030,634.24 | 🟢 Ok |
| Salários e Ordenados | 2026-05 | 1.036.981,14 | -1,036,981.14 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-01 | 165.535,40 | -165,535.40 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-02 | 153.599,88 | -153,599.88 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-03 | 158.090,76 | -158,090.76 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-04 | 177.035,98 | -177,035.98 | 🟢 Ok |
| Despesas com Pessoal - Benefícios | 2026-05 | 151.835,73 | -151,835.73 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-01 | 348.587,38 | -348,587.38 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-02 | 378.472,42 | -378,472.42 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-03 | 386.418,76 | -386,418.76 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-04 | 368.533,09 | -368,533.09 | 🟢 Ok |
| Despesas com Pessoal - Impostos | 2026-05 | 434.843,30 | -434,843.30 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-01 | 146.903,10 | -146,903.10 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-02 | 250.263,50 | -250,263.50 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-03 | 210.885,63 | -210,885.63 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-04 | 219.383,89 | -219,383.89 | 🟢 Ok |
| Despesas com Pessoal - Provisões | 2026-05 | 215.962,81 | -215,962.81 | 🟢 Ok |
| Despesas Administrativas | 2026-01 | 729.098,59 | -729,098.59 | 🟢 Ok |
| Despesas Administrativas | 2026-02 | 641.510,53 | -641,510.53 | 🟢 Ok |
| Despesas Administrativas | 2026-03 | 800.652,70 | -800,652.70 | 🟢 Ok |
| Despesas Administrativas | 2026-04 | 758.492,38 | -758,492.38 | 🟢 Ok |
| Despesas Administrativas | 2026-05 | 718.487,85 | -718,487.85 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-01 | 435.280,84 | 435,280.84 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-02 | (236.182,05) | -236,182.05 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-03 | 563.816,24 | 563,816.24 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-04 | (252.579,84) | -252,579.84 | 🟢 Ok |
| RESULTADO OPERACIONAL | 2026-05 | (257.782,05) | -257,782.05 | 🟢 Ok |
| Outras Receitas | 2026-01 | 682.963,50 | 682,963.50 | 🟢 Ok |
| Outras Receitas | 2026-02 | 744.719,44 | 744,719.44 | 🟢 Ok |
| Outras Receitas | 2026-03 | 894.549,38 | 894,549.38 | 🟢 Ok |
| Outras Receitas | 2026-04 | 779.948,12 | 779,948.12 | 🟢 Ok |
| Outras Receitas | 2026-05 | 635.221,79 | 635,221.79 | 🟢 Ok |
| Outras Despesas | 2026-01 | 178.869,30 | -178,869.30 | 🟢 Ok |
| Outras Despesas | 2026-02 | 268.003,97 | -268,003.97 | 🟢 Ok |
| Outras Despesas | 2026-03 | 294.475,66 | -294,475.66 | 🟢 Ok |
| Outras Despesas | 2026-04 | 179.155,35 | -179,155.35 | 🟢 Ok |
| Outras Despesas | 2026-05 | 0,00 | 0.00 | 🟢 Ok |