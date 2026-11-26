# Resultados e análises no test

Os casos são selecionados automaticamente pelas diferenças de NDCG@10. As interpretações usam títulos, texto e qrels. Grau zero pode representar ausência de julgamento ou julgamento zero. Os scores têm escalas próprias de cada método.

| Método | P@10 | Recall@10 | MAP@10 | NDCG@10 |
|---|---:|---:|---:|---:|
| lexical | 0.2173 | 0.1477 | 0.1176 | 0.3067 |
| semantic | 0.2433 | 0.1550 | 0.1108 | 0.3167 |
| hybrid | 0.2542 | 0.1735 | 0.1334 | 0.3465 |
| reranking | 0.2498 | 0.1646 | 0.1380 | 0.3546 |

## Lexical e semântico

### Vantagem lexical em PLAIN-1473

kohlrabi

NDCG@10 lexical 1.0000, semântico 0.0000. Diferença semântico menos lexical -1.0000.

Top-5 lexical

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-4455 | 1 | 11.551641 | Glucoraphanin and 4-hydroxyglucobrassicin contents in seeds of 59 cultivars of broccoli, raab, kohlrabi, radish, cauliflower, brussels sprouts, kal... |
| 2 | MED-10 | 0 | 0.000000 | Statin Use and Breast Cancer Survival: A Nationwide Cohort Study from Finland |
| 3 | MED-1000 | 0 | 0.000000 | Neurobehavioral function and low-level exposure to brominated flame retardants in adolescents: a cross-sectional study |
| 4 | MED-1002 | 0 | 0.000000 | Polybrominated diphenyl ethers (PBDEs), hydroxylated PBDEs (OH-PBDEs), and measures of thyroid function in second trimester pregnant women in California |
| 5 | MED-1003 | 0 | 0.000000 | In Utero and Childhood Polybrominated Diphenyl Ether (PBDE) Exposures and Neurodevelopment in the CHAMACOS Study |

Top-5 semantic

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-3947 | 0 | 0.220233 | Hibiscus anthocyanins rich extract-induced apoptotic cell death in human promyelocytic leukemia cells. |
| 2 | MED-4660 | 0 | 0.217313 | Variability of iodine content in common commercially available edible seaweeds. |
| 3 | MED-3441 | 0 | 0.215631 | Marine edible algae as disease preventers. |
| 4 | MED-3447 | 0 | 0.212799 | Seaweed prevents breast cancer? |
| 5 | MED-5024 | 0 | 0.212490 | Disseminated chlorellosis in a dog. |

O termo técnico kohlrabi aparece no título de MED-4455, primeiro no BM25. O Top-5 semântico contém hibisco, algas e chlorellosis, todos com grau zero. A correspondência literal preserva a entidade da consulta curta neste caso.

### Vantagem lexical em PLAIN-2081

shelf life

NDCG@10 lexical 1.0000, semântico 0.0000. Diferença semântico menos lexical -1.0000.

Top-5 lexical

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-4303 | 1 | 14.888169 | Oxidative stability and shelf-life evaluation of selected culinary oils. |
| 2 | MED-1182 | 0 | 11.615438 | Fruit and Soil Quality of Organic and Conventional Strawberry Agroecosystems |
| 3 | MED-2700 | 0 | 10.848875 | The effect of blood removal on oxidation and shelf life of broiler breast meat. |
| 4 | MED-2671 | 0 | 10.132013 | Microbiology of fresh and restructured lamb meat: a review. |
| 5 | MED-859 | 0 | 8.858098 | gamma-Irradiation dose: effects on baby-leaf spinach ascorbic acid, carotenoids, folate, alpha-tocopherol, and phylloquinone concentrations. |

Top-5 semantic

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-1378 | 0 | 0.415398 | Longevity and diet. Myth or pragmatism? |
| 2 | MED-2422 | 0 | 0.386265 | A statistical regression model for the estimation of acrylamide concentrations in French fries for excess lifetime cancer risk assessment. |
| 3 | MED-2510 | 0 | 0.385624 | Comparative and meta-analytic insights into life extension via dietary restriction. |
| 4 | MED-4715 | 0 | 0.381752 | Effects of date ( Phoenix dactylifera L., Medjool or Hallawi Variety) consumption by healthy subjects on serum glucose and lipid levels and on seru... |
| 5 | MED-1433 | 0 | 0.373248 | Dietary Advanced Glycation End Products and Aging |

MED-4303 contém shelf-life no título e é o primeiro relevante do BM25. Os documentos semânticos devem ser interpretados pela evidência da tabela, que distingue conservação de alimentos de outros sentidos de life. A diferença de NDCG não prova qual componente interno do bi-encoder causou o erro.

### Vantagem lexical em PLAIN-1288

grapes

NDCG@10 lexical 0.7382, semântico 0.1299. Diferença semântico menos lexical -0.6083.

Top-5 lexical

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-1538 | 1 | 10.136298 | A premeal snack of raisins decreases mealtime food intake more than grapes in young children. |
| 2 | MED-1533 | 1 | 9.788668 | An after-school snack of raisins lowers cumulative food intake in young children. |
| 3 | MED-2085 | 0 | 7.078445 | Antiplatelet, anticoagulant, and fibrinolytic activity in vitro of extracts from selected fruits and vegetables. |
| 4 | MED-2663 | 1 | 7.045413 | A berry thought-provoking idea: the potential role of plant polyphenols in the treatment of age-related cognitive disorders. |
| 5 | MED-1795 | 1 | 7.020840 | Fruit consumption and risk of type 2 diabetes: results from three prospective longitudinal cohort studies |

Top-5 semantic

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-3200 | 0 | 0.426423 | Prospective study of grapefruit intake and risk of breast cancer in postmenopausal women: the Multiethnic Cohort Study |
| 2 | MED-3207 | 0 | 0.424967 | The grapefruit: an old wine in a new glass? Metabolic and cardiovascular perspectives |
| 3 | MED-398 | 0 | 0.424967 | The grapefruit: an old wine in a new glass? Metabolic and cardiovascular perspectives |
| 4 | MED-3210 | 0 | 0.424322 | The effects of daily consumption of grapefruit on body weight, lipids, and blood pressure in healthy, overweight adults. |
| 5 | MED-2083 | 0 | 0.414134 | Grape juice, but not orange juice or grapefruit juice, inhibits human platelet aggregation. |

O Top-5 semântico traz quatro títulos sobre grapefruit e um sobre grape juice. Os quatro primeiros têm grau zero. O BM25 recupera estudos de uvas, passas e frutas com graus positivos. A proximidade entre grapes e grapefruit produz uma confusão temática observável no ranking.

### Vantagem semântica em PLAIN-3026

Vitamin C-Enriched Bacon

NDCG@10 lexical 0.0000, semântico 0.6309. Diferença semântico menos lexical +0.6309.

Top-5 lexical

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-4976 | 0 | 12.398821 | Airborne mutagens produced by frying beef, pork and a soy-based food. |
| 2 | MED-1601 | 0 | 10.889457 | Survey of naturally and conventionally cured commercial frankfurters, ham, and bacon for physio-chemical characteristics that affect bacterial growth. |
| 3 | MED-5131 | 0 | 10.782970 | Vitamin B12 sources and bioavailability. |
| 4 | MED-5188 | 0 | 10.255330 | Meat intake and bladder cancer risk in 2 prospective cohort studies. |
| 5 | MED-4353 | 0 | 10.132310 | Effects of dietary proteins on plasma lipoprotein levels in normal subjects: interaction with dietary cholesterol. |

Top-5 semantic

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-3157 | 0 | 0.511538 | Effect of vitamin C supplements on physical performance. |
| 2 | MED-4470 | 2 | 0.478327 | Effects of vitamins C and E on N-nitroso compound formation, carcinogenesis, and cancer. |
| 3 | MED-922 | 0 | 0.462909 | The effect of vegetarian diet on selected essential nutrients in children. |
| 4 | MED-981 | 0 | 0.440646 | Plasma total homocysteine status of vegetarians compared with omnivores: a systematic review and meta-analysis. |
| 5 | MED-904 | 0 | 0.432066 | A systematic review and meta-analysis of the effects of pasteurization on milk vitamins, and evidence for raw milk consumption and other health-rel... |

MED-4470, sobre vitaminas C e E e formação de compostos N-nitroso, é relevante de grau 2. A busca semântica o coloca no Top-10, enquanto o lexical não recupera relevantes no Top-10. É um caso de variação de vocabulário entre o título popular da pergunta e a descrição científica do mecanismo.

### Vantagem semântica em PLAIN-1537

low-carb diets

NDCG@10 lexical 0.0663, semântico 0.6618. Diferença semântico menos lexical +0.5956.

Top-5 lexical

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-4880 | 0 | 21.467781 | Effects of very-low-carbohydrate (horsemeat- or beef-based) diets and restricted feeding on weight gain, feed and energy efficiency, as well as ser... |
| 2 | MED-3149 | 0 | 7.554382 | Four therapeutic diets: adherence and acceptability. |
| 3 | MED-3273 | 0 | 7.525025 | The low-methionine content of vegan diets may make methionine restriction feasible as a life extension strategy. |
| 4 | MED-4353 | 0 | 7.309936 | Effects of dietary proteins on plasma lipoprotein levels in normal subjects: interaction with dietary cholesterol. |
| 5 | MED-1257 | 0 | 7.302578 | Protein and coronary heart disease: the role of different protein sources. |

Top-5 semantic

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-4515 | 1 | 0.662327 | The effect of a plant-based low-carbohydrate ("Eco-Atkins") diet on body weight and blood lipid concentrations in hyperlipidemic subjects. |
| 2 | MED-4880 | 0 | 0.609447 | Effects of very-low-carbohydrate (horsemeat- or beef-based) diets and restricted feeding on weight gain, feed and energy efficiency, as well as ser... |
| 3 | MED-4514 | 1 | 0.596239 | Low-carbohydrate diets and all-cause and cause-specific mortality: Two cohort Studies |
| 4 | MED-1616 | 1 | 0.587011 | Very-low-carbohydrate ketogenic diet v. low-fat diet for long-term weight loss: a meta-analysis of randomised controlled trials. |
| 5 | MED-2586 | 1 | 0.558424 | Systematic review and meta-analysis of clinical trials of the effects of low carbohydrate diets on cardiovascular risk factors. |

O primeiro resultado lexical é MED-4880, com grau zero, apesar da expressão low-carb em seu resumo. O primeiro semântico, MED-4515, tem grau positivo e trata da dieta Eco-Atkins em pessoas. O contraste mostra que coincidência de termos não assegura alinhamento com os julgamentos.

### Vantagem semântica em PLAIN-2470

Is Milk Good for Our Bones?

NDCG@10 lexical 0.1419, semântico 0.7206. Diferença semântico menos lexical +0.5787.

Top-5 lexical

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-4897 | 0 | 13.433445 | Milk consumption: aggravating factor of acne and promoter of chronic diseases of Western societies. |
| 2 | MED-4839 | 0 | 10.453357 | Migrating fish bone presenting as acute onset of neck lump. |
| 3 | MED-4901 | 0 | 9.962712 | Antioxidant status in humans after consumption of blackberry (Rubus fruticosus L.) juices with and without defatted milk. |
| 4 | MED-4396 | 0 | 9.743850 | Milk consumption and acne in adolescent girls. |
| 5 | MED-1337 | 2 | 9.454569 | Milk intake and risk of hip fracture in men and women: a meta-analysis of prospective cohort studies. |

Top-5 semantic

| Posição | Documento | Grau | Score | Título |
|---:|---|---:|---:|---|
| 1 | MED-1337 | 2 | 0.623737 | Milk intake and risk of hip fracture in men and women: a meta-analysis of prospective cohort studies. |
| 2 | MED-4682 | 0 | 0.564368 | Calcium absorption in Australian osteopenic post-menopausal women: an acute comparative study of fortified soymilk to cows' milk. |
| 3 | MED-3228 | 1 | 0.563492 | Dietary protein and bone health: harmonizing conflicting theories. |
| 4 | MED-1340 | 2 | 0.562234 | Milk Consumption During Teenage Years and Risk of Hip Fractures in Older Adults |
| 5 | MED-4722 | 1 | 0.537530 | Dietary protein and bone health: a systematic review and meta-analysis. |

O lexical mistura leite e outros temas, como MED-4839 sobre uma espinha de peixe no pescoço. O semântico prioriza trabalhos sobre leite e fraturas. A ligação entre bones e fracture representa variação de vocabulário observável nos textos, compatível com a vantagem semântica.

## Efeito do reranking

### Maior ganho em PLAIN-1409

industrial toxins

NDCG@10 híbrido 0.0000, reranking 0.4226, diferença +0.4226.

| Documento | Grau | Antes | Depois | Título |
|---|---:|---:|---:|---|
| MED-1958 | 1 | 36 | 1 | Congener-specific levels of dioxins and dibenzofurans in U.S. food and estimated daily dioxin toxic equivalent intake. |
| MED-3590 | 1 | 13 | 2 | Male reproductive organs are at risk from environmental hazards |
| MED-5073 | 0 | 15 | 3 | Polyphenols and antioxidant properties of almond skins: influence of industrial processing. |
| MED-4807 | 0 | 14 | 4 | Presence and Characterization of Shiga Toxin-Producing Escherichia coli and Other Potentially Diarrheagenic E. coli Strains in Retail Meats |
| MED-1598 | 0 | 37 | 5 | Cigarette Smoke Toxins Deposited on Surfaces: Implications for Human Health |
| MED-1144 | 0 | 4 | 6 | Perceived risks of conventional and organic produce: pesticides, pathogens, and natural toxins. |
| MED-1675 | 0 | 2 | 7 | Industrial, not fruit fructose intake is associated with the severity of liver fibrosis in genotype 1 chronic hepatitis C patients. |
| MED-1570 | 0 | 5 | 8 | Ciguatera: recent advances but the risk remains. |
| MED-1689 | 0 | 16 | 9 | Effect of tomato industrial processing on phenolic profile and antiplatelet activity. |
| MED-2650 | 1 | 26 | 10 | Inadvertent exposure to xenoestrogens. |
| MED-1697 | 0 | 9 | 11 | Effect of Tomato Industrial Processing (Different Hybrids, Paste, and Pomace) on Inhibition of Platelet Function In Vitro, Ex Vivo, and In Vivo |
| MED-4870 | 0 | 10 | 20 | First detection of anatoxin-a in human and animal dietary supplements containing cyanobacteria. |
| MED-4602 | 0 | 3 | 28 | Manufactured uncertainty: protecting public health in the age of contested science and product defense. |
| MED-3385 | 0 | 1 | 31 | Popcorn-worker lung caused by corporate and regulatory negligence: an avoidable tragedy. |
| MED-1572 | 0 | 7 | 34 | Ciguatera fish poisoning. A southern California epidemic. |
| MED-4799 | 0 | 6 | 35 | Clostridium difficile in Retail Meat Products, USA, 2007 |
| MED-4976 | 0 | 8 | 40 | Airborne mutagens produced by frying beef, pork and a soy-based food. |

O Top-10 híbrido não contém relevantes. O reranker promove MED-1958 e MED-3590 às primeiras posições. Seus títulos abordam dioxinas e perigos ambientais, aproximando a lista do tema de toxicantes. Essa é uma interpretação dos pares e movimentos, sem acesso ao mecanismo interno do modelo.

### Segundo maior ganho em PLAIN-1320

Harvard Physicians’ Study II

NDCG@10 híbrido 0.1989, reranking 0.5710, diferença +0.3721.

| Documento | Grau | Antes | Depois | Título |
|---|---:|---:|---:|---|
| MED-2760 | 1 | 9 | 1 | Multivitamins in the Prevention of Cancer in Men: The Physicians’ Health Study II Randomized Controlled Trial |
| MED-4929 | 0 | 4 | 2 | Vitamins E and C in the Prevention of Cardiovascular Disease in Men: The Physicians’ Health Study II Randomized Trial |
| MED-2758 | 1 | 6 | 3 | Multivitamins in the Prevention of Cardiovascular Disease in Men: The Physicians' Health Study II Randomized Controlled Trial |
| MED-1986 | 0 | 8 | 4 | Long-term morbidity and mortality of overweight adolescents. A follow-up of the Harvard Growth Study of 1922 to 1935. |
| MED-2761 | 1 | 18 | 5 | Who uses multivitamins? A cross-sectional study in the Physicians' Health Study. |
| MED-3932 | 0 | 21 | 6 | Caffeine and risk of Parkinson disease in a large cohort of men and women |
| MED-5124 | 0 | 31 | 7 | Egg Consumption and Cardiovascular Disease and Mortality The Physicians' Health Study |
| MED-761 | 0 | 2 | 8 | The counseling practices of internists. |
| MED-4228 | 0 | 40 | 9 | Circulating insulin-like growth factor (IGF) peptides and prostate cancer risk: a systematic review and meta-analysis |
| MED-728 | 0 | 7 | 10 | Barriers to providing nutrition counseling cited by physicians: a survey of primary care practitioners. |
| MED-1549 | 0 | 5 | 13 | Physicians' health habits are associated with lifestyle counseling for hypertensive patients. |
| MED-1053 | 0 | 10 | 15 | Physician disclosure of healthy personal behaviors improves credibility and ability to motivate. |
| MED-1543 | 0 | 3 | 20 | Patient-related diet and exercise counseling: do providers' own lifestyle habits matter? |
| MED-2112 | 0 | 1 | 27 | How evidence-based medicine biases physicians against nutrition. |

MED-2760 e MED-2758 contêm Physicians' Health Study II no título e têm grau positivo. O reranking promove esses resultados e MED-2761. A consulta contém um caractere de substituição na fonte, reproduzido aqui. O modelo preserva resultados ligados ao estudo mesmo com essa representação.

### Métrica estável em PLAIN-1008

deafness

NDCG@10 híbrido 0.0000, reranking 0.0000, diferença +0.0000.

| Documento | Grau | Antes | Depois | Título |
|---|---:|---:|---:|---|
| MED-4668 | 0 | 2 | 1 | Cretinism revisited. |
| MED-899 | 0 | 33 | 2 | Milk-induced pulmonary disease in infants (Heiner syndrome). |
| MED-3621 | 0 | 42 | 3 | Dental X-rays and Risk of Meningioma |
| MED-3937 | 0 | 20 | 4 | Traumatic brain injuries in illustrated literature: experience from a series of over 700 head injuries in the Asterix comic books. |
| MED-4694 | 0 | 5 | 5 | Total visual blindness is protective against breast cancer. |
| MED-3023 | 0 | 34 | 6 | Relationship between the prenatal exposure to low-level of mercury and the size of a newborn's cerebellum. |
| MED-3354 | 0 | 38 | 7 | Lip colour affects perceived sex typicality and attractiveness of human faces. |
| MED-5135 | 0 | 26 | 8 | West syndrome in an infant with vitamin B12 deficiency in the absence of macrocytic anaemia. |
| MED-3319 | 0 | 13 | 9 | Epidemiologic Investigation of Immune-Mediated Polyradiculoneuropathy among Abattoir Workers Exposed to Porcine Brain |
| MED-3863 | 0 | 3 | 10 | Sensitive skin: closing in on a physiological cause. |
| MED-901 | 0 | 1 | 11 | Cow's milk allergy is associated with recurrent otitis media during childhood. |
| MED-900 | 0 | 6 | 16 | Cow's milk allergy in Thai children. |
| MED-2036 | 0 | 10 | 17 | Sensitivity-related illness: the escalating pandemic of allergy, food intolerance and chemical sensitivity. |
| MED-3355 | 0 | 9 | 20 | Recent fat intake modulates fat taste sensitivity in lean and overweight subjects. |
| MED-3761 | 0 | 8 | 33 | General practice consultations: is there any point in being positive? |
| MED-1519 | 0 | 4 | 41 | Improved performance on clerical tasks associated with administration of peppermint odor. |
| MED-4883 | 0 | 7 | 49 | [Flatufonia--or the musical anus]. |

O NDCG@10 permanece zero, mas os documentos mudam. Portanto, estabilidade da métrica não significa estabilidade do ranking. O Top-10 continua sem documentos julgados relevantes.

### Maior perda em PLAIN-3085

The Difficulty of Arriving at a Vitamin D Recommendation

NDCG@10 híbrido 1.0000, reranking 0.2372, diferença -0.7628.

| Documento | Grau | Antes | Depois | Título |
|---|---:|---:|---:|---|
| MED-4575 | 0 | 12 | 1 | Vitamin D: extraskeletal health. |
| MED-714 | 0 | 4 | 2 | Towards prevention of vitamin D deficiency and beyond: knowledge gaps and research needs in vitamin D nutrition and public health. |
| MED-919 | 0 | 6 | 3 | Evaluation, treatment, and prevention of vitamin D deficiency: an Endocrine Society clinical practice guideline. |
| MED-716 | 0 | 9 | 4 | VITAMIN D: A D-LIGHTFUL SOLUTION FOR HEALTH |
| MED-4573 | 2 | 2 | 5 | Low Vitamin D Status: Definition, Prevalence, Consequences and Correction |
| MED-4566 | 0 | 7 | 6 | Taking vitamin D with the largest meal improves absorption and results in higher serum levels of 25-hydroxyvitamin D. |
| MED-3990 | 0 | 10 | 7 | Vitamin D supplementation for prevention of mortality in adults. |
| MED-4872 | 0 | 5 | 8 | Safety considerations and potential interactions of vitamins: should vitamins be considered drugs? |
| MED-961 | 0 | 15 | 9 | Vitamin D(3) is more potent than vitamin D(2) in humans. |
| MED-3985 | 0 | 17 | 10 | Vitamin D deficiency treated by consuming UVB-irradiated mushrooms |
| MED-3988 | 0 | 3 | 11 | Vitamin D2 Is as Effective as Vitamin D3 in Maintaining Circulating Concentrations of 25-Hydroxyvitamin D |
| MED-4570 | 2 | 1 | 12 | Vitamin D supplement doses and serum 25-hydroxyvitamin D in the range associated with cancer prevention. |
| MED-3987 | 0 | 8 | 18 | Comparison of vitamin D2 and vitamin D3 supplementation in raising serum 25-hydroxyvitamin D status: a systematic review and meta-analysis |

MED-4570 e MED-4573 ocupam as duas primeiras posições híbridas com grau 2. O reranker promove materiais amplos sobre vitamina D sem grau positivo e rebaixa esses dois documentos. A afinidade temática dos títulos promovidos não coincide com a relevância atribuída nos qrels.

## Avaliação do RAG

Dois integrantes avaliaram as 20 respostas de forma independente, embaralhadas e sem a condição. As citações de doc_ids em B ainda permitem inferir a condição. As divergências foram resolvidas por consenso. A fidelidade de A e B usa os mesmos Top-5 como evidência. Rastreabilidade em A é N/A e fica fora da média.

| Critério | n | Concordância exata | Kappa ponderado |
|---|---:|---:|---:|
| fidelidade | 20 | 1.00 | 1.00 |
| completude | 20 | 0.90 | 0.74 |
| utilidade | 20 | 0.90 | 0.83 |
| rastreabilidade | 10 | 1.00 | N/A |

| Condição | Fidelidade | Completude | Utilidade | Rastreabilidade |
|---|---:|---:|---:|---:|
| A | 0.70 | 1.80 | 1.20 | N/A |
| B | 1.90 | 1.70 | 1.90 | 2.00 |

As 20 respostas analisadas usam limite de 1.024 tokens nas duas condições. Duas respostas de A terminaram pelo limite de geração.

### Melhora em PLAIN-2430

Preventing Brain Loss with B Vitamins?

A resposta A aproxima prevenção de declínio cognitivo de redução de atrofia. B cita MED-994 e MED-980 e contrapõe MED-986 sobre cognição. A evidência que permite essa distinção chegou ao contexto. A fidelidade sobe de 1 para 2. A também atingiu o limite de geração, uma limitação adicional.

Contexto enviado: MED-994, MED-980, MED-5128, MED-986, MED-4929. P@5 0.60, Recall@5 0.0652, Hit@5 1.

| Documento enviado | Lexical | Semântico | Híbrido | Reranking |
|---|---:|---:|---:|---:|
| MED-994 | 1 | 1 | 1 | 1 |
| MED-980 | 2 | 2 | 2 | 2 |
| MED-5128 | >100 | 4 | 10 | 3 |
| MED-986 | 8 | 3 | 4 | 4 |
| MED-4929 | 86 | 20 | 23 | 5 |

Resposta A

The idea that B vitamins can prevent "brain loss" (cognitive decline and dementia) is one of the most heavily researched areas in nutritional neurology. 

The short answer is **yes, B vitamins can help prevent cognitive decline, but primarily in specific groups of people—most notably older adults with elevated homocysteine levels or pre-existing nutritional deficiencies.** Taking high doses of B vitamins is not a universal "cure-all" or guarantee against brain aging for everyone.

Here is a breakdown of what the science actually says about B vitamins and brain health.

---

### 1. The Key Players: B6, B9 (Folate), and B12
While all B vitamins support nervous system function, three are particularly crucial for brain health:
*   **Vitamin B12 (Cobalamin):** Essential for maintaining myelin (the protective sheath around nerves) and producing red blood cells. A deficiency can cause memory loss, confusion, and irreversible neurological damage.
*   **Vitamin B9 (Folate/Folic Acid):** Crucial for DNA synthesis and cellular repair.
*   **Vitamin B6 (Pyridoxine):** Helps the body process amino acids and produce neurotransmitters (like serotonin and dopamine).

### 2. The Mechanism: Homocysteine
The primary way B vitamins protect the brain is by regulating an amino acid in the blood called **homocysteine**. 

*   Vitamins B6, B9, and B12 work together to break down homocysteine into other, harmless chemicals.
*   **The Problem:** High levels of homocysteine are toxic to neurons, damage blood vessels in the brain, and are strongly associated with an increased risk of stroke, cognitive decline, and Alzheimer’s disease.
*   **The Solution:** Supplementing with these B vitamins lowers homocysteine levels. 

### 3. What the Clinical Research Shows
Large-scale clinical trials have yielded nuanced results:

*   **The VITACOG Study (Oxford University):** One of the most famous trials looked at elderly people with "Mild Cognitive Impairment" (a precursor to dementia). It found that giving high doses of B6, B12, and folic acid **slowed the rate of brain shrinkage (atrophy) by up to 7thfold** in areas of the brain vulnerable to Alzheimer's disease—*but only in participants who had high baseline levels of homocysteine.*
*   **General Populations:** When B vitamins are given to healthy older adults with normal homocysteine levels and no B vitamin deficiency, they generally **do not** show a significant improvement in cognitive function. 

### 4. Who Benefits Most?
You are most likely to protect your brain health with B vitamins if you fall into one of these categories:
*   **Older Adults (Age 50+):** Ability to absorb Vitamin B12 from food declines with age because stomach acid decreases.
*   **Vegetarians and Vegans:** Plant-based diets naturally lack Vitamin B12 unless fortified.
*   **People with Gastrointestinal Disorders:** Conditions like Celiac disease, Crohn’s disease, or those who have had weight-loss surgery often cannot absorb B vitamins properly.
*   **Individuals Taking Certain Medications:** Proton pump inhibitors (PPIs) for acid reflux, metformin for diabetes, and certain anti-seizure medications can deplete B vitamin levels.
*   **Heavy Drinkers:** Alcohol interferes with the absorption of B vitamins, particularly B1 (thiamine) and B12.

---

### Best Food Sources of Brain-Healthy B Vitamins
Before turning to supplements, you can get plenty of B vitamins through a balanced diet:
*   **Vitamin B12:** Meat, fish, poultry, eggs, dairy, and fortified cereals/nutritional yeast.
*   **Folate (B9):** Dark leafy greens (spinach, kale), broccoli, brussels sprouts, beans, lentils, and avocados.
*   **Vitamin B6:** Chickpeas, tuna, salmon, chicken breast, potatoes, and bananas.

### Important Caveats & Safety
*   **Get Tested First:** Ask your doctor to check your **Vitamin B12** and **homocysteine** levels before starting high-dose supplements. 
*   **More Isn't Always Better:** While B vitamins are water-soluble (meaning excess is usually peed out), very high doses of certain B vitamins can cause problems. For example, excessive Vitamin B6 over a long period can cause nerve damage (neuropathy), and high folic acid can mask a B12 deficiency, delaying its diagnosis.

### The Bottom Line
B vitamins are essential maintenance tools for your brain. If you are deficient, correcting that deficiency is critical for preventing cognitive decline. However, if your levels are already normal, popping a high-dose B-complex vitamin is unlikely to reverse aging or supercharge your memory on its own.

- fidelidade 1. Avaliador 1: A redução da atrofia nos grupos avaliados encontra respaldo em MED-994 e MED-980. A ressalva de MED-986 impede concluir que haja prevenção do declínio cognitivo ou justificar recomendações específicas para subgrupos. Avaliador 2: MED-994 e MED-980 sustentam a menor atrofia nos grupos estudados. Contudo, MED-986 limita as inferências sobre prevenção do declínio cognitivo e recomendações para subgrupos.
- completude 2. Avaliador 1: Aborda os mecanismos de ação das vitaminas B, os resultados de pesquisas, os grupos potencialmente beneficiados e as limitações da suplementação, encerrando com uma conclusão diretamente relacionada à pergunta. Avaliador 2: Aborda a função das vitaminas B, a homocisteína, os resultados sobre atrofia cerebral, os grupos de interesse e os cuidados com suplementação.
- utilidade 1. Avaliador 1: Oferece informações relevantes, mas confere à menor atrofia um significado clínico mais conclusivo do que os dados autorizam. Avaliador 2: Ajuda a identificar os grupos potencialmente beneficiados, mas a associação entre redução da atrofia e prevenção do declínio cognitivo exige maior cautela.
- rastreabilidade N/A. Sem contexto externo fornecido.

Resposta B

Based on the provided documents, high-dose B-vitamin treatment (consisting of folic acid, vitamin B6, and vitamin B12) can slow brain atrophy in elderly individuals with mild cognitive impairment [MED-994, MED-980]. Specifically, this treatment has been shown to:

* Slow whole brain volume shrinkage and significantly reduce (by up to seven-fold) cerebral atrophy in gray matter regions specifically vulnerable to Alzheimer's disease, such as the medial temporal lobe [MED-994].
* Lower plasma homocysteine levels, which directly leads to a decrease in gray matter atrophy and thereby slows cognitive decline in participants with high baseline homocysteine levels (above the median of 11 µmol/L or >13 µmol/L) [MED-994, MED-980].

However, regarding overall cognitive function and the prevention of dementia, the evidence is mixed or indicates that further trials are needed:
* While low vitamin B-12 status is associated with more rapid cognitive decline [MED-5128], a systematic review and meta-analysis of randomized controlled trials found that B-vitamin supplementation does not appear to improve cognitive function in individuals with or without existing cognitive impairment [MED-986]. 
* Further trials are still required to determine if B-vitamin supplementation can actually prevent the progression to dementia or delay the development of Alzheimer's disease [MED-994, MED-980, MED-5128, MED-986].

- fidelidade 2. Avaliador 1: MED-994 e MED-980 dão suporte aos resultados de atrofia e homocisteína, enquanto MED-5128 apresenta dados observacionais e MED-986 justifica a prudência quanto aos efeitos cognitivos. Avaliador 2: Os achados de atrofia e homocisteína são fundamentados por MED-994 e MED-980; MED-5128 fornece evidências observacionais, e MED-986 recomenda cautela na interpretação cognitiva.
- completude 2. Avaliador 1: Separa os resultados referentes à atrofia e à vitamina B12 das dúvidas sobre a evolução para demência. Avaliador 2: Aborda a redução da atrofia cerebral em idosos com comprometimento cognitivo leve e as incertezas sobre cognição e prevenção de demência.
- utilidade 2. Avaliador 1: Delimita os desfechos e a população estudada, além de assinalar a necessidade de novos ensaios. Avaliador 2: Delimita os possíveis benefícios a populações e desfechos específicos, evitando apresentar a suplementação como prevenção comprovada da demência.
- rastreabilidade 2. Avaliador 1: As afirmações sobre atrofia cerebral, homocisteína e desempenho cognitivo são acompanhadas de referências aos MED-994, MED-980, MED-5128 e MED-986. Avaliador 2: Os resultados sobre atrofia cerebral e homocisteína remetem a MED-994 e MED-980; a discussão cognitiva também cita MED-5128 e MED-986.

### Pouca diferença na conclusão em PLAIN-2450

Are Organic Foods Safer?

A e B concluem que a segurança dos orgânicos depende do aspecto considerado: menos resíduos de pesticidas e menor risco de bactérias resistentes, sem diferença consistente em contaminação bacteriana. Completude e utilidade permanecem em 2. A diferença está na fidelidade, que sobe de 1 para 2: A acrescenta afirmações sobre normas regulatórias e segurança aguda que os cinco documentos não sustentam, enquanto B restringe-se a MED-1140, MED-1178 e MED-1179 e explicita a falta de evidência clínica. MED-1173, relevante com grau 2, chegou ao contexto, mas não foi citado; MED-1178 é o único relevante usado na resposta.

Contexto enviado: MED-1140, MED-1178, MED-1144, MED-1179, MED-1173. P@5 0.40, Recall@5 0.0526, Hit@5 1.

| Documento enviado | Lexical | Semântico | Híbrido | Reranking |
|---|---:|---:|---:|---:|
| MED-1140 | 2 | 4 | 3 | 1 |
| MED-1178 | 1 | 3 | 1 | 2 |
| MED-1144 | 6 | 2 | 4 | 3 |
| MED-1179 | 3 | 1 | 2 | 4 |
| MED-1173 | 4 | 10 | 6 | 5 |

Resposta A

The short answer is **no, organic foods are not inherently "safer"** than conventionally grown foods in terms of acute toxicity or the risk of foodborne illness. Both types of food must meet the same rigorous federal safety standards. 

However, "safer" can mean different things depending on whether you are talking about chemical residues, nutritional content, or environmental impact. 

Here is a breakdown of what the science says about the safety of organic versus conventional foods:

### 1. Pesticide Residues
* **The Difference:** Organic farming generally prohibits the use of synthetic pesticides, fertilizers, and GMOs. Instead, it relies on natural substances (such as copper sulfate or pyrethrins). 
* **What the Science Says:** Organic foods **do** have significantly lower levels of synthetic pesticide residues compared to conventional foods. 
* **The Safety Angle:** Both organic and conventional foods fall well below the safety limits for pesticide residues established by regulatory bodies like the EPA (Environmental Protection Agency) and the FDA (Food and Drug Administration). Major health organizations, including the American Academy of Pediatrics, note that while the long-term cumulative effects of low-level pesticide exposure are still being studied, current levels on conventional foods are generally considered safe for the general population.

### 2. Bacteria and Foodborne Illness (E. coli, Salmonella)
* **The Difference:** Organic farmers often use animal manure as fertilizer rather than synthetic chemical fertilizers.
* **What the Science Says:** Studies show **no consistent difference** in the rates of bacterial contamination (such as *E. coli* or *Salmonella*) between organic and conventional produce and meats. 
* **The Safety Angle:** Foodborne illness is primarily driven by how food is handled, washed, stored, and cooked, rather than how it was grown. Proper washing is essential for both organic and conventional produce.

### 3. Antibiotic-Resistant Bacteria
* **The Difference:** Organic livestock cannot be treated with routine antibiotics. Conventional livestock often receive antibiotics to prevent disease and promote growth.
* **What the Science Says:** The routine use of antibiotics in conventional agriculture contributes to the rise of antibiotic-resistant bacteria, which is a major public health concern. 
* **The Safety Angle:** Organic meat and dairy pose a **lower risk** of contributing to antibiotic resistance, making organic options arguably "safer" on a macro, public-health scale, even if the meat on your plate isn't inherently safer to eat today.

### 4. Nutrition
* **The Science Says:** Major reviews (such as a large Stanford University study) have found **little to no significant nutritional differences** between organic and conventional foods. Both provide similar levels of vitamins, minerals, and macronutrients. Some studies suggest organic crops may have slightly higher levels of antioxidants, but researchers generally agree these differences are minor and do not have a measurable impact on human health.

---

### The Takeaway
If your primary concern is **acute safety** (avoiding food poisoning or acute toxicity), organic and conventional foods are equally safe. 

You might choose organic if you want to:
* Minimize your daily exposure to synthetic pesticide residues.
* Support farming practices that avoid synthetic fertilizers and reduce agricultural runoff.
* Reduce the spread of antibiotic-resistant bacteria through meat production.

Ultimately, public health experts emphasize that **eating a diet rich in fruits and vegetables—whether organic or conventional—is far more important for your health** than whether or not those fruits and vegetables are organic.

- fidelidade 1. Avaliador 1: MED-1140 e MED-1178 respaldam a menor presença de resíduos e as diferenças de resistência bacteriana. As afirmações amplas sobre segurança aguda e normas regulatórias ultrapassam o escopo investigado. Avaliador 2: A redução de resíduos e as diferenças na resistência bacteriana são sustentadas por MED-1140 e MED-1178. Generalizações sobre regulamentação e segurança aguda excedem a investigação.
- completude 2. Avaliador 1: Discute resíduos, patógenos, resistência bacteriana e nutrição, encerrando a análise. Avaliador 2: Diferencia segurança microbiológica, resíduos de pesticidas, resistência bacteriana e aspectos nutricionais dos alimentos orgânicos e convencionais.
- utilidade 2. A distinção entre resíduos de pesticidas, contaminação bacteriana e resistência a antibióticos ajuda a compreender diferentes aspectos da segurança dos alimentos orgânicos. Apesar dessa utilidade, as conclusões gerais sobre segurança aguda e regulamentação exigem cautela; a nota 2 privilegia a abrangência informativa da resposta.
- rastreabilidade N/A. Sem contexto externo fornecido.

Resposta B

Based on the provided documents, whether organic foods are safer depends on the specific safety aspect being considered:

* **Pesticide Residues:** Organic foods generally contain fewer agrochemical residues and present a lower risk of contamination with detectable pesticide residues compared to conventional produce [MED-1140, MED-1178]. Consumption of organic diets is associated with reduced exposure to pesticides and lower urinary pesticide levels in children [MED-1178, MED-1179]. However, actual levels of contamination in both food types are generally well below acceptable limits [MED-1140], and differences in the risk of exceeding maximum allowed limits are small [MED-1178]. 
* **Antibiotic-Resistant Bacteria:** The risk for isolating bacteria resistant to three or more antibiotics has been found to be higher in conventional chicken and pork than in organic alternatives [MED-1178].
* **Other Contaminants and Pathogens:** There are no identified differences between organic and conventional foods regarding environmental contaminants like heavy metals [MED-1140]. Additionally, the risks for *Escherichia coli* contamination and bacterial contamination in retail chicken and pork do not differ significantly based on farming methods [MED-1178]. Evidence is extremely limited or inconclusive regarding other hazards such as biological pesticides, endogenous plant toxins, pathogenic microorganisms, and mycotoxins [MED-1140]. 
* **Clinical Health Outcomes:** Human studies have found no significant differences between populations consuming organic versus conventional foods regarding clinical allergic outcomes (such as eczema, wheeze, or atopic sensitization) or symptomatic *Campylobacter* infection [MED-1178]. Furthermore, studies in adults have not identified clinically meaningful differences in biomarker or nutrient levels [MED-1178], and there are no well-powered human studies directly demonstrating overall health benefits or disease protection from an organic diet [MED-1179].

In summary, while organic foods may reduce exposure to pesticide residues and antibiotic-resistant bacteria [MED-1178, MED-1179], current scientific evidence is insufficient to conclude that "organic" automatically equals "safe" in a generalized manner [MED-1140].

- fidelidade 2. Avaliador 1: MED-1140, MED-1178 e MED-1179 respaldam os resultados sobre resíduos, resistência bacteriana e a limitação das evidências clínicas. Avaliador 2: Os resultados relativos a resíduos, resistência bacteriana e insuficiência de evidências clínicas encontram fundamento em MED-1140, MED-1178 e MED-1179.
- completude 2. Avaliador 1: Contempla contaminação, resíduos, resistência de bactérias e resultados clínicos. Avaliador 2: Compara resíduos de pesticidas, bactérias resistentes, outros contaminantes e desfechos clínicos, reconhecendo as lacunas das evidências.
- utilidade 2. Avaliador 1: Esclarece que a avaliação de segurança varia conforme o desfecho considerado. Avaliador 2: Permite distinguir a redução de determinadas exposições da demonstração de benefícios clínicos ou de maior segurança global.
- rastreabilidade 2. Avaliador 1: As comparações sobre resíduos de pesticidas, resistência bacteriana, contaminação e desfechos clínicos são acompanhadas de referências aos MED-1140, MED-1178 e MED-1179, presentes na lista de evidências. Avaliador 2: As comparações sobre resíduos, resistência bacteriana e desfechos clínicos são vinculadas a MED-1140, MED-1178 e MED-1179 ao longo da resposta.

### RAG não resolve a necessidade em PLAIN-238

How Chemically Contaminated Are We?

B descreve fontes de exposição, mas não quantifica a carga corporal pedida. MED-4739 é relevante e chegou à posição 2 após estar na posição 31 do híbrido. MED-2391 mede contaminação em alimentos, não uma carga corporal populacional. O conjunto Top-5 não fornece uma estimativa global. A seleção limitada de contexto e a ausência de explicitação dessa lacuna na geração mantêm utilidade em 1. O ganho em fidelidade não implica resposta completa à necessidade.

Contexto enviado: MED-2391, MED-4739, MED-2493, MED-2994, MED-1957. P@5 0.20, Recall@5 0.0185, Hit@5 1.

| Documento enviado | Lexical | Semântico | Híbrido | Reranking |
|---|---:|---:|---:|---:|
| MED-2391 | >100 | 2 | 4 | 1 |
| MED-4739 | 61 | 26 | 31 | 2 |
| MED-2493 | 100 | 19 | 27 | 3 |
| MED-2994 | 26 | 52 | 26 | 4 |
| MED-1957 | 20 | >100 | 43 | 5 |

Resposta A

To answer the question **“How chemically contaminated are we?”** we have to look at it through two lenses: **body burden** (what is inside us right now) and **environmental exposure** (what surrounds us). 

The short answer is: **Every human on Earth carries a cocktail of synthetic chemicals in their blood, fat, and organs.** 

Thanks to modern biomonitoring (such as studies by the U.S. Centers for Disease Control and Prevention [CDC] and equivalent agencies worldwide), we know that industrial chemicals, heavy metals, plastics, and pesticides are now a standard part of human biology.

Here is a breakdown of what science tells us about how chemically contaminated we really are.

---

### 1. The "Body Burden" (What’s Inside Us)
Biomonitoring studies routinely find hundreds of synthetic chemicals in average human blood and urine samples. Some of the most notable categories include:

*   **PFAS ("Forever Chemicals"):** Found in non-stick pans, waterproof clothing, and firefighting foam. Blood tests by the CDC consistently find PFAS in **97% to 99% of Americans**. They bioaccumulate, meaning they stay in the body for years and build up over time.
*   **Phthalates and Parabens:** Used in plastics, cosmetics, lotions, and shampoos to make plastics flexible and fragrances last. These endocrine disruptors are found in the urine of the vast majority of the population, as they are processed and eliminated relatively quickly, but constant daily exposure ensures they are always present.
*   **BPA (Bisphenol A):** Used in plastics and the lining of food cans. Studies frequently find BPA metabolites in over 90% of people tested.
*   **Pesticides and Herbicides:** Residues of agricultural chemicals (like glyphosate, the active ingredient in Roundup) are routinely found in the urine of people living in both rural and urban areas.
*   **Heavy Metals:** Lead, mercury, cadmium, and arsenic are present in low levels in almost everyone, stemming from industrial emissions, old infrastructure, and diet (e.g., mercury in fish).

### 2. The Rise of Microplastics
One of the most alarming recent discoveries is that we are not just contaminated by chemical *compounds*, but by solid plastic particles. 
*   Microplastics have recently been detected in human **blood, lungs, placenta tissue, breast milk, and even deep within the vascular system**. 
*   While we know these particles are there, scientists are still racing to understand what the long-term health consequences are of having plastic circulating in our bodies.

### 3. Pre-Industrial vs. Modern Humans
To put this in perspective, toxicologists often talk about the concept of the **"uncontaminated control group."** Today, it is nearly impossible to find a human being—even newborns—whose blood is entirely free of industrial chemicals. 
*   Babies are born "pre-polluted"; umbilical cord blood studies have routinely found hundreds of industrial chemicals and pollutants that crossed the placenta from the mother.
*   Humans who lived prior to the 20th century did not have these chemicals in their bodies because the vast majority of synthetic chemicals (over 350,000 are now registered globally) did not exist before the Industrial Revolution.

---

### 4. Should We Panic? (Dose vs. Presence)
While the presence of these chemicals sounds terrifying, toxicologists emphasize an important scientific rule: **"The dose makes the poison."**

*   **Detection $\neq$ Disease:** Just because a chemical can be detected in your body does not automatically mean it is making you sick. Analytical instruments today can detect substances in parts per trillion—the equivalent of a single drop of water in 20 Olympic-sized swimming pools. 
*   **Low-Dose and Cocktail Effects:** The traditional model of toxicology looks at one chemical at a time. However, humans are exposed to a daily "cocktail" of hundreds of low-level chemicals simultaneously. Scientists are increasingly concerned about **synergistic effects**—how different chemicals might interact with and amplify each other inside the body over decades.

### 5. Known Health Impacts
While low-level exposure is a gray area, we have clear evidence that higher or chronic exposures to certain modern chemicals are linked to:
*   **Endocrine Disruption:** Interfering with hormones, affecting thyroid function, metabolism, and reproductive health (falling sperm counts globally are partly attributed to chemical exposure).
*   **Cancer:** Certain chemicals (like benzene, asbestos, and some agricultural pesticides) are well-established carcinogens.
*   **Neurological Development:** Lead, mercury, and certain flame retardants are known to impact brain development in fetuses and young children.

---

### The Takeaway
How chemically contaminated are we? **Ubiquitously, but mostly at very low doses.** 

Chemical contamination is now a fundamental baseline condition of modern human life. You cannot completely avoid it through diet or lifestyle alone, because these chemicals are in the rain

- fidelidade 0. Avaliador 1: MED-2391 e MED-4739 evidenciam a existência de exposição, sem confirmar sua universalidade, os percentuais relativos a PFAS e BPA, as afirmações sobre microplásticos ou a maior parte dos números citados. Avaliador 2: MED-2391 e MED-4739 demonstram exposição, mas não estabelecem que seja universal nem sustentam os percentuais de PFAS e BPA, as alegações sobre microplásticos e a maioria dos valores apresentados.
- completude 1. Avaliador 1: Descreve diferentes tipos de exposição química e seus possíveis efeitos sobre a saúde, mas a frase final é interrompida, deixando a conclusão incompleta. Avaliador 2: Apresenta categorias de contaminantes, fontes de exposição e possíveis efeitos sobre a saúde, mas termina com uma frase incompleta.
- utilidade 1. Avaliador 1: Introduz o conceito de carga corporal, porém a interrupção e os diversos números sem respaldo comprometem seu valor informativo. Avaliador 2: Introduz o conceito de carga corporal e exemplos de exposição, porém as estimativas sem referências específicas e a interrupção do texto limitam sua interpretação.
- rastreabilidade N/A. Sem contexto externo fornecido.

Resposta B

Based on the provided documents, contemporary reproductive-aged women, their offspring, and the general American public face chemical contamination and toxicant exposures from multiple sources:

* **Food Contamination:** Persistent organic pollutants (POPs)—including perfluorinated compounds (PFCs), organochlorine pesticides (such as DDT and its metabolites, endosulfans, and aldrin), and polychlorinated biphenyls (PCBs)—have been detected in U.S. food samples (such as catfish, salmon, yogurt, potatoes, and olive oil) despite product bans [MED-2391]. Additionally, catfish feed and its ingredients (such as soybean meal) have been found to be contaminated with PCDDs and PCDFs [MED-1957], and caramel colorings manufactured with ammonia catalysts can contain 2- and 4-methylimidazole contaminants [MED-2994].
* **Daily Exposures and Vulnerable Populations:** Reproductive-aged women and unborn children face an "unprecedented onslaught of toxicant exposures from myriad sources in their day-to-day life," including gestational consumption of contaminated seafood containing mercury [MED-4739]. Furthermore, developmental and daily environmental exposures to common chemicals and pollutants (such as cigarette smoke and dioxin-like compounds) are linked to potential long-term health consequences, including impacts on the developing immune system, reproductive, metabolic, and neurodegenerative diseases [MED-2493, MED-2493].

- fidelidade 2. Avaliador 1: As formas de exposição e os efeitos mencionados são respaldados por MED-2391, MED-1957, MED-2994, MED-4739 e MED-2493. Avaliador 2: MED-2391, MED-1957, MED-2994, MED-4739 e MED-2493 fundamentam as vias de exposição e os efeitos descritos.
- completude 1. Avaliador 1: Enumera diferentes vias de exposição, sem dimensionar a carga corporal ou esclarecer que os estudos não permitem estimar sua magnitude global. Avaliador 2: Identifica contaminantes, fontes de exposição e populações vulneráveis, sem estimar a magnitude da carga química corporal ou explicitar os limites dessa estimativa.
- utilidade 1. Avaliador 1: Esclarece as fontes de exposição, mas atende parcialmente à pergunta sobre a extensão da contaminação. Avaliador 2: Ajuda a reconhecer fontes de exposição química, mas não esclarece suficientemente quanto essas exposições representam em termos de contaminação corporal.
- rastreabilidade 2. Avaliador 1: A resposta vincula os exemplos de contaminação alimentar e exposição ambiental aos MED-2391, MED-1957, MED-2994, MED-4739 e MED-2493. A repetição do último identificador é redundante, mas não impede sua localização. Avaliador 2: As informações sobre contaminantes alimentares remetem a MED-2391, MED-1957 e MED-2994; as exposições e possíveis efeitos à saúde são associados a MED-4739 e MED-2493.

