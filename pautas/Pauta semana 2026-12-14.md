# Pauta da semana — 17 a 23/12/2026 (planejada para 14 a 20/12)

Instagram @ousadia.ia · 7 posts · um por dia às 12:00 (São Paulo)
Linha criativa: sátira cinematográfica (Guia de Copy, seções 4, 5 e 6). Status: **aprovada pelo Hudson e agendada no Buffer em 16/12** (Instagram, 12:00, de 17 a 23/12). As datas foram empurradas 3 dias (os posts de 14 e 15/12 não saíram), e a ordem continua a mesma.

**Versão que vai ao ar (decisão do Hudson em 16/12):** sem geração de imagens por enquanto. Os 7 posts foram feitos no padrão de texto sobre fundo (`scripts/gen_post.py` + `posts/2026-12-17-semana.json`), com os mesmos conceitos e legendas e as cores variadas da paleta. O Reels "O recesso" virou um carrossel de 7 slides. Estáticos em 1080×1080 e carrosséis em 1080×1350. As cenas e os prompts abaixo ficam guardados para quando houver imagens.

**Peças de marca já geradas (para a versão com cenas)** (repositório ousadia-posts, pasta `posts/`, com `scripts/gen_assinatura.py` + `posts/2026-12-17-assinaturas.json`):
- Slides finais 4:5 dos carrosséis: `2026-12-17-corredor-do-atendimento-assinatura.jpg`, `2026-12-20-a-pesagem-anual-assinatura.jpg`, `2026-12-22-a-reuniao-de-equipe-assinatura.jpg`
- Cena final do Reels em 9:16: `2026-12-19-o-recesso-assinatura.jpg` e `.mp4` (3 s, o ponto salta do balão e a frase entra)
- Faixas de rodapé dos estáticos (1080×200, para os 15% de baixo da imagem 4:5): `2026-12-18-o-presente-faixa.png`, `2026-12-21-cartao-de-natal-da-agencia-faixa.png`, `2026-12-23-a-meia-de-natal-faixa.png`

## Visão geral

| Data | Formato | Pilar | Nicho | Conceito |
|---|---|---|---|---|
| Qui 17/12 | Carrossel (8) | Provocação | Clínica de estética | **Corredor do Atendimento**: uma gôndola de supermercado só com os produtos do "responder quando der". |
| Sex 18/12 | Estático | Dor no bolso | Harmonização facial | **O presente**: na recepção fechada, um presente embrulhado com o cartão "De: seu anúncio. Para: a clínica vizinha." |
| Sáb 19/12 | Reels (11 cenas) | Nina SDR em ação | Cirurgia plástica | **O recesso**: a clínica fecha para as festas e as mensagens se acumulam como cartas de Natal até virarem avalanche. |
| Dom 20/12 | Carrossel (8) | Faça a conta | Academia / estúdio premium | **A pesagem anual**: a conta da pergunta sem resposta feita com objetos da academia, até a balança marcar "−R$ 230.400". |
| Seg 21/12 | Estático | Anti agência | Clínica médica | **O cartão de Natal da agência**: "Boas festas! Seu contrato renova em janeiro." |
| Ter 22/12 | Carrossel (8) | Time ao lado | Consultório odontológico | **A reunião de equipe**: uma mesa enorme em que todos os crachás dizem "você". |
| Qua 23/12 | Estático | Portfólio (Agente de Cobrança) | Clínica de estética | **A meia de Natal**: uma meia laranja cheia de boletos vencidos, com a etiqueta "Pendurado desde março." |

**Variedade:** 6 nichos, os 7 pilares (um por dia) e o Portfólio uma vez só. Nenhum post repete as ideias já usadas: velório da venda, caixinha de leite "DESAPARECIDA", 22h47, domingo 7h12, "Digite 1", "Post bonito não paga aluguel", relatório × lado e 30 por mês.
**Fio da semana:** é a semana antes do Natal, então quatro conceitos usam objetos de fim de ano (presente, recesso, cartão, meia). Cada um tem a sua piada e a sua imagem-símbolo.
**Estáticos:** como são uma imagem só, a assinatura entra como **faixa no rodapé** da própria cena (símbolo do balão com o ponto que salta, frase de fechamento e "feito por ousadIA"). Carrosséis e Reels terminam numa cena de assinatura cheia. **Cores (pedido do Hudson em 16/12): variar os temas da paleta, com o laranja como acento.** Na semana: creme, tinta, pêssego, branco e um só fundo laranja (o carrossel de terça 22/12).
**Números:** todos os valores são exemplos hipotéticos e aparecem assim na legenda.

**Cauda de estilo para todos os prompts** (já incluída em cada um): *photorealistic, cinematic, natural light, subtle surreal touch, muted desaturated palette, orange #FF4D00 used only as a single accent, 35mm film grain, shallow depth of field, no real brands, no logos, no recognizable people.*

**Cena final padrão (carrossel e Reels):** gerar com `scripts/gen_assinatura.py`, que tem os temas da paleta (laranja, tinta, creme, branco, pêssego) e o destaque no trecho final da frase. O prompt abaixo era para o fundo laranja e fica só como referência.
> Prompt: *"Flat solid orange #FF4D00 background, minimal brand end card, centered white speech-bubble icon with two small dots inside and a third larger dot jumping out of the bubble, bold Archivo Black white headline text "[FRASE]", small text at the bottom "feito por ousadIA", clean, lots of negative space, [9:16 ou 4:5] aspect ratio."* No Reels, o ponto salta em animação de 1 s.

---

## 1. Quinta 17/12 — Carrossel — "Corredor do Atendimento"

- **Formato:** carrossel, 8 slides, 4:5
- **Pilar:** Provocação · **Nicho:** clínica de estética
- **Conceito:** o "responder quando der" vira uma gôndola de supermercado, com produtos que toda clínica compra sem perceber e que só levam cliente embora.

**Slide 1 — Capa**
- Cena: corredor de supermercado sob luz fria de fim de tarde. Uma dona de clínica de estética, de jaleco branco e de costas, empurra o carrinho. Placa laranja pendurada no teto.
- Texto na cena (placa): **"Corredor 7: Atendimento. Tudo em oferta."**
- Prompt: *"Wide shot of a quiet Brazilian supermarket aisle at dusk, cold fluorescent light mixed with natural window light, a woman in a white aesthetic-clinic coat seen from behind pushing a shopping cart, a hanging aisle sign in orange #FF4D00 reading "Corredor 7: Atendimento. Tudo em oferta.", shelves full of plain generic packages, photorealistic, cinematic, subtle surreal touch, muted desaturated palette, orange only as accent, 35mm film grain, shallow depth of field, no real brands, no logos, no recognizable faces, 4:5 aspect ratio."*

**Slide 2 — Lata "Respondo Quando Der®"**
- Cena: close de uma lata de conserva na prateleira, rótulo simples, etiqueta de preço com validade vencida.
- Texto na cena (rótulo + etiqueta): **"Respondo Quando Der® — validade: vencida ontem"**
- Prompt: *"Close-up of a single tin can on a supermarket shelf, plain cream label with bold black text "Respondo Quando Der®", small shelf price tag in orange #FF4D00 reading "validade: vencida ontem", slightly dented can, dust on the lid, natural side light, photorealistic product photography with cinematic mood, subtle surreal touch, muted palette, no real brands, 4:5 aspect ratio."*

**Slide 3 — Caixa "Vou Ver e Te Retorno®"**
- Cena: caixa de cereal tombada, aberta e vazia; só sai poeira.
- Texto na cena (caixa): **"Vou Ver e Te Retorno® — retorno não incluso"**
- Prompt: *"A cereal box lying open on a supermarket shelf, completely empty, a small puff of dust coming out, box design plain cream with bold black text "Vou Ver e Te Retorno®" and an orange #FF4D00 seal reading "retorno não incluso", natural window light, photorealistic, cinematic, subtle surreal touch, muted palette, no real brands, 4:5 aspect ratio."*

**Slide 4 — Frasco "Desculpa a Demora®"**
- Cena: prateleira inteira de frascos idênticos, um gasto até o fim, com etiqueta de "uso diário".
- Texto na cena (rótulo): **"Desculpa a Demora® — uso diário. Não devolve cliente."**
- Prompt: *"Row of identical plain pump bottles on a supermarket shelf, one in front almost empty and heavily used, label reads "Desculpa a Demora®", small orange #FF4D00 sticker reading "uso diário. Não devolve cliente.", soft natural light, photorealistic, cinematic, subtle surreal touch, muted palette, no real brands, 4:5 aspect ratio."*

**Slide 5 — Pacote "Áudio de 4 Minutos®"**
- Cena: pacote gigante, desproporcional na prateleira, com um fone de ouvido embolado em cima.
- Texto na cena (pacote): **"Áudio de 4 Minutos® — ninguém escuta até o fim"**
- Prompt: *"An absurdly oversized snack bag squeezed onto a supermarket shelf, crushing the products beside it, tangled earphones on top, the bag reads "Áudio de 4 Minutos®" with an orange #FF4D00 burst reading "ninguém escuta até o fim", photorealistic, cinematic, natural light, surreal scale, muted palette, no real brands, 4:5 aspect ratio."*

**Slide 6 — Freezer "Lead Congelado®"**
- Cena: freezer horizontal com gelo. Dentro, embalagens congeladas em formato de balão de conversa.
- Texto na cena (etiqueta do freezer): **"Lead Congelado® — perguntou o preço em março"**
- Prompt: *"Supermarket chest freezer with frost on the glass, inside frozen packages shaped like chat speech bubbles covered in ice crystals, an orange #FF4D00 freezer label reading "Lead Congelado® — perguntou o preço em março", cold blue light with a warm window glow, photorealistic, cinematic, subtle surreal touch, muted palette, no real brands, 4:5 aspect ratio."*

**Slide 7 — A virada**
- Cena: no fim do corredor, a gôndola está vazia, com um único produto laranja, limpo e iluminado pela luz da janela. O carrinho da dona está ao lado, sem nada dos produtos anteriores.
- Texto na cena (etiqueta de gôndola): **"Resposta na hora. Não vende em pacote."**
- Prompt: *"End of a supermarket aisle, shelves almost empty, one single minimalist orange #FF4D00 package glowing in a beam of natural window light, shelf tag reading "Resposta na hora. Não vende em pacote.", an empty shopping cart parked beside it, calm and hopeful mood, photorealistic, cinematic, subtle surreal touch, muted palette, no real brands, 4:5 aspect ratio."*

**Slide 8 — Assinatura**
- Fundo creme (tema creme, "custa caro." em laranja escuro), símbolo do balão com o ponto que salta, **"Responder quando der custa caro."** e "feito por ousadIA".

**Legenda**
```
Corredor 7. Atendimento.
Tudo em oferta.

Respondo Quando Der®. Validade vencida.
Vou Ver e Te Retorno®. Caixa vazia.
Desculpa a Demora®. Uso diário.
Lead Congelado®. Perguntou o preço em março.

Ninguém compra isso de propósito.
Mas toda semana alguém passa no caixa com o carrinho cheio.

E a conta não vem no cupom.
Vem na cliente que perguntou o valor da sessão
e agendou com quem respondeu primeiro.

Agência te vende pacote fechado e vai embora.
A gente monta o atendimento que a sua clínica precisa
e fica do seu lado até ele responder na hora.

Resposta na hora não vende em pacote.

Coragem para fazer diferente.

#ousadia #clinicadeestetica #atendimentowhatsapp #inteligenciaartificial #empreendedorismo #donodeclinica
```

**Teste da Vaca Roxa:** para o scroll (supermercado absurdo) ✓ · funciona no mudo ✓ · todo dono de clínica se reconhece em algum produto e manda para um amigo ✓ · sem logo, a gôndola com o único produto laranja é OusadIA ✓ · reforça anti agência / "fica do seu lado" ✓ · ideia única e diferente do Reels ✓ · fecha com a assinatura ✓

---

## 2. Sexta 18/12 — Estático — "O presente"

- **Formato:** estático, 4:5
- **Pilar:** Dor no bolso · **Nicho:** harmonização facial
- **Conceito:** o anúncio pago pela clínica embrulha a cliente de presente para a concorrência, porque ninguém respondeu.

**Cena-símbolo**
- Cena: recepção elegante de uma clínica de harmonização, à noite, luzes apagadas e árvore de Natal piscando ao fundo. No balcão, um presente perfeito com laço laranja. O cartão pendurado no laço está em foco. Ao lado, um celular com a tela acesa e uma mensagem sem resposta.
- Texto na cena (cartão do presente): **"De: seu anúncio. Para: a clínica vizinha."**
- Texto secundário (tela do celular, pequeno): "Oi, tem horário essa semana?"
- Rodapé: faixa tinta (tema negativo, "de presente." em laranja) com o símbolo, **"Pare de dar cliente de presente."** e "feito por ousadIA".
- Prompt: *"Elegant aesthetic clinic reception at night, lights off, a softly blinking Christmas tree in the background, on the marble counter a perfectly wrapped gift box with a large orange #FF4D00 satin bow, a handwritten gift tag in sharp focus reading "De: seu anúncio. Para: a clínica vizinha.", next to it a smartphone with a lit screen showing an unanswered chat message "Oi, tem horário essa semana?", moody window light from the street, photorealistic, cinematic, subtle surreal touch, muted desaturated palette, orange only as accent, 35mm film grain, shallow depth of field, no real brands, no people, 4:5 aspect ratio. Leave the bottom 15% calm for a footer band."*

**Legenda**
```
Embrulhado com capricho.
Laço laranja.
Cartão escrito à mão.

De: seu anúncio.
Para: a clínica vizinha.

Ela viu o seu anúncio.
Mandou mensagem às 21h.
Perguntou se tinha horário essa semana.

Ninguém respondeu.
Às 21h20, outra clínica respondeu.

Você pagou pelo clique.
A vizinha ficou com a agenda.

Agência te entrega o anúncio e mostra quantas pessoas viram.
A gente mostra quantas viraram agenda.
E fica do seu lado para que a resposta saia na hora.

Neste Natal, pare de dar cliente de presente.

Coragem para fazer diferente.

#ousadia #harmonizacaofacial #trafegopago #atendimentowhatsapp #inteligenciaartificial #donodeclinica
```

**Teste da Vaca Roxa:** para o scroll (o cartão do presente é a piada inteira) ✓ · funciona no mudo e como meme ✓ · todo dono que paga anúncio manda para um colega ✓ · sem logo: laço laranja + "anúncio que paga o concorrente" ✓ · reforça "quantas viraram agenda" / ao lado ✓ · ideia única ✓ · assinatura ✓

---

## 3. Sábado 19/12 — Reels — "O recesso"

- **Formato:** Reels, 9:16, cerca de 28 s, sem fala, só trilha (sugestão: música natalina de caixinha de música que vai desafinando)
- **Pilar:** Nina SDR em ação · **Nicho:** cirurgia plástica
- **Conceito:** a clínica fecha para as festas e cada mensagem que chega vira uma carta passando por baixo da porta, até a avalanche de janeiro. Na virada, a outra porta tem a Nina SDR respondendo cada carta na hora.

**Cena 1 (2,5 s)** — Porta de vidro de uma clínica de cirurgia plástica, guirlanda na porta. Mão cola um cartaz.
- Texto na cena (cartaz): **"Fechado para as festas. Voltamos 05/01."**
- Prompt: *"Vertical shot of the glass entrance door of an upscale plastic surgery clinic, a Christmas wreath hanging, a hand taping a paper sign reading "Fechado para as festas. Voltamos 05/01.", late afternoon natural light, photorealistic, cinematic, subtle surreal touch, muted palette, orange #FF4D00 accent only on the tape, 35mm film grain, no real brands, 9:16."*

**Cena 2 (2 s)** — Do lado de fora, uma mulher de costas, com mala de rodinha e gorro natalino, gira a chave e vai embora.
- Texto na cena: nenhum (a chave girando é a ação)
- Prompt: *"Vertical medium shot from behind of a woman with a rolling suitcase and a Santa hat locking the clinic glass door and walking away down a sunny street, natural light, photorealistic, cinematic, muted palette, no recognizable face, no real brands, 9:16."*

**Cena 3 (2,5 s)** — Dentro da recepção vazia, o primeiro envelope desliza por baixo da porta. Selo laranja em forma de balão de conversa.
- Texto na cena (envelope): **"Oi! Quanto custa a consulta?"**
- Prompt: *"Low angle inside an empty clinic reception, a single envelope sliding under the glass door onto the floor, the envelope has an orange #FF4D00 wax seal shaped like a chat bubble and handwriting reading "Oi! Quanto custa a consulta?", quiet dust in the light beams, photorealistic, cinematic, subtle surreal touch, 9:16."*

**Cena 4 (2,5 s)** — Calendário de parede marca 26/12. Dezenas de envelopes cobrem o tapete.
- Texto na cena (calendário): **"26 DEZ"** · (envelope em destaque): **"Ainda tem horário em janeiro?"**
- Prompt: *"Vertical shot of a clinic reception floor covered by dozens of envelopes with orange chat-bubble seals, a wall calendar in the background showing "26 DEZ", one envelope in focus reading "Ainda tem horário em janeiro?", soft natural light, photorealistic, cinematic, surreal accumulation, 9:16."*

**Cena 5 (2,5 s)** — Réveillon: fogos pela janela, cartas já na altura do balcão.
- Texto na cena (envelope sobre o balcão): **"31/12 · 23h58 · Oi, alguém aí?"**
- Prompt: *"Clinic reception at night, fireworks bursting outside the window, envelopes piled up to the height of the reception counter, one envelope on top in focus reading "31/12 · 23h58 · Oi, alguém aí?", fireworks reflected in the glass, photorealistic, cinematic, subtle surreal touch, muted palette with orange seals as accents, 9:16."*

**Cena 6 (2,5 s)** — Um boneco de neve feito de envelopes no meio da recepção, com uma plaquinha no pescoço.
- Texto na cena (plaquinha): **"Respondo depois das festas"**
- Prompt: *"Surreal snowman built entirely from paper envelopes standing in the middle of an empty clinic reception, a small cardboard sign hanging on its neck reading "Respondo depois das festas", orange #FF4D00 seals as buttons, soft winter window light, photorealistic, cinematic, deadpan humor, 9:16."*

**Cena 7 (2 s)** — Teia de aranha no telefone da recepção; ao lado, a plaquinha de balcão.
- Texto na cena (plaquinha): **"Volto já"**
- Prompt: *"Macro shot of a reception desk phone covered in cobwebs, a small desk sign beside it reading "Volto já", dust floating in a sunbeam, photorealistic, cinematic, muted palette, 9:16."*

**Cena 8 (2,5 s)** — 05/01. A dona abre a porta e é soterrada por uma avalanche de envelopes.
- Texto na cena (calendário ao fundo): **"05 JAN"**
- Prompt: *"Vertical shot, a woman in a white coat seen from behind opening the clinic glass door as an avalanche of envelopes pours out over her feet, wall calendar in the background showing "05 JAN", morning natural light, photorealistic, cinematic, surreal comedic moment, no recognizable face, 9:16."*

**Cena 9 (2,5 s)** — Close: ela abre um envelope. O bilhete diz tudo.
- Texto na cena (bilhete): **"Obrigada! Já marquei em outra clínica."**
- Prompt: *"Close-up of hands opening an envelope with an orange chat-bubble seal, a short handwritten note inside reading "Obrigada! Já marquei em outra clínica.", shallow depth of field, soft morning light, photorealistic, cinematic, 9:16."*

**Cena 10 (3 s) — A virada** — Corte para outra clínica, mesma noite de réveillon. A recepção está fechada, mas um balão laranja de conversa flutua sobre o balcão e carimba cada envelope que entra. Nenhuma carta no chão.
- Texto na cena (carimbo no envelope): **"Respondido · 31/12 · 23h58"** · (crachá do balão): **"Nina SDR"**
- Prompt: *"Same style clinic reception at night with fireworks outside, but the floor is clean, a glowing orange #FF4D00 3D chat bubble with a small name badge reading "Nina SDR" floats above the counter and stamps each incoming envelope with a red-orange ink stamp reading "Respondido · 31/12 · 23h58", neat stack of answered envelopes, warm calm light, photorealistic, cinematic, magical realism, 9:16."*

**Cena 11 (2,5 s) — Assinatura** — Fundo tinta (tema negativo, "Seu atendimento, não." em laranja), o ponto salta do balão, **"Sua clínica tira férias. Seu atendimento, não."** e "feito por ousadIA".

**Legenda**
```
Fechado para as festas.
Voltamos 05/01.

No dia 23, a primeira mensagem.
"Oi! Quanto custa a consulta?"

No dia 26, mais vinte.
No réveillon, uma às 23h58: "Oi, alguém aí?"

Ninguém estava.

Em 5 de janeiro a porta abriu.
E a resposta mais comum foi:
"Obrigada, já marquei em outra clínica."

Dezembro é quando muita gente decide.
Quem decide no recesso não espera janeiro.

Agência te deseja boas festas e volta em fevereiro.
A gente deixa a Nina SDR atendendo no recesso:
responde, tira a dúvida e oferece os horários de janeiro.
E a gente fica do seu lado para ajustar cada conversa.

Sua clínica tira férias.
Seu atendimento, não.

Coragem para fazer diferente.

#ousadia #cirurgiaplastica #atendimentowhatsapp #inteligenciaartificial #ninasdr #donodeclinica
```

**Teste da Vaca Roxa:** para o scroll (cartas viram avalanche e boneco de neve) ✓ · funciona no mudo ✓ · sazonal e compartilhável ("manda pro sócio antes do recesso") ✓ · sem logo: balão laranja + "responder quando der" ✓ · reforça Nina SDR + time ao lado ✓ · conceito próprio, nenhum outro post usa cartas, porta ou recesso ✓ · assinatura ✓
**Cuidado CFM:** nenhuma menção a procedimento, resultado ou paciente; a piada é a porta fechada.

---

## 4. Domingo 20/12 — Carrossel — "A pesagem anual"

- **Formato:** carrossel, 8 slides, 4:5
- **Pilar:** Faça a conta · **Nicho:** academia / estúdio premium
- **Conceito:** a conta da pergunta sem resposta feita com objetos da academia (anilha, armário, quadro de treino), até a balança de bioimpedância mostrar o peso que a academia perde sem ver.
- **Números (exemplo hipotético):** plano anual de R$ 4.800 × 4 perguntas sem resposta por mês = R$ 19.200/mês = R$ 230.400/ano.

**Slide 1 — Capa**
- Cena: estúdio premium à noite, luzes apagadas. Uma única esteira está ligada e a tela mostra uma notificação.
- Texto na cena (tela da esteira): **"21h14 · Oi, quanto é o plano anual?"**
- Prompt: *"Dark premium boutique gym at night, all lights off, a single treadmill turned on with its screen glowing, the screen shows a chat notification "21h14 · Oi, quanto é o plano anual?" with an orange #FF4D00 notification dot, city lights through floor-to-ceiling windows, photorealistic, cinematic, subtle surreal touch, muted palette, no real brands, no people, 4:5 aspect ratio."*

**Slide 2 — Uma pergunta**
- Cena: uma anilha de ferro no piso emborrachado, com o valor gravado no metal.
- Texto na cena (anilha): **"1 plano anual · R$ 4.800 (exemplo)"**
- Prompt: *"Close-up of a heavy iron weight plate lying on a rubber gym floor, engraved text on the metal reading "1 plano anual · R$ 4.800 (exemplo)", chalk dust, side natural light, photorealistic, cinematic, muted palette, orange #FF4D00 accent only on a thin painted rim, 4:5 aspect ratio."*

**Slide 3 — Quatro por mês**
- Cena: fileira de armários do vestiário, quatro com etiqueta e porta aberta, todos vazios.
- Texto na cena (etiquetas): **"4 perguntas sem resposta por mês"**
- Prompt: *"Row of sleek locker-room lockers, four of them with open doors and completely empty, each with a small orange #FF4D00 label, a strip of tape across them reading "4 perguntas sem resposta por mês", soft natural light, photorealistic, cinematic, subtle surreal touch, muted palette, 4:5 aspect ratio."*

**Slide 4 — O mês**
- Cena: quadro branco de treino do dia, mas a "série" anotada é uma conta.
- Texto na cena (quadro): **"4 × R$ 4.800 = R$ 19.200 por mês"**
- Prompt: *"Gym whiteboard where the workout of the day is usually written, instead it shows a hand-written calculation in black marker "4 × R$ 4.800 = R$ 19.200 por mês" with the result circled in orange #FF4D00 marker, kettlebells blurred in the foreground, natural light, photorealistic, cinematic, 4:5 aspect ratio."*

**Slide 5 — O ano**
- Cena: calendário anual na parede da recepção do estúdio, os 12 meses riscados.
- Texto na cena (rodapé do calendário): **"× 12 meses = R$ 230.400"**
- Prompt: *"A large year wall calendar in a boutique gym reception, all twelve months crossed out with a thick marker, bottom of the calendar hand-written "× 12 meses = R$ 230.400" in orange #FF4D00, natural window light, photorealistic, cinematic, muted palette, 4:5 aspect ratio."*

**Slide 6 — A pesagem**
- Cena: balança de bioimpedância no centro do estúdio vazio, sob um foco de luz. O visor mostra o resultado em vermelho, e uma plaquinha no chão diz o que é.
- Texto na cena (visor): **"−R$ 230.400"** · (plaquinha): **"Pesagem anual. Ninguém quer ver."**
- Prompt: *"A professional body-composition scale alone in the middle of an empty boutique gym under a single spotlight, its digital display reading "−R$ 230.400", a small floor sign beside it reading "Pesagem anual. Ninguém quer ver.", dramatic natural light, photorealistic, cinematic, subtle surreal touch, muted palette with orange #FF4D00 accent on the sign, 4:5 aspect ratio."*

**Slide 7 — A virada**
- Cena: o dono do estúdio sentado no banco de supino, com alguém do time ao lado e um notebook aberto entre os dois. O celular no banco mostra a resposta saindo na hora.
- Texto na cena (tela do celular): **"Respondido às 21h14."**
- Prompt: *"Two people sitting side by side on a gym bench at night, seen from behind or in soft profile with no recognizable faces, a laptop open between them, a smartphone on the bench showing an orange #FF4D00 chat reply bubble and the text "Respondido às 21h14.", warm practical light, sense of partnership, photorealistic, cinematic, 4:5 aspect ratio."*

**Slide 8 — Assinatura**
- Fundo pêssego ("Some no silêncio." em laranja escuro), símbolo, **"O dinheiro não some no anúncio. Some no silêncio."** e "feito por ousadIA".

**Legenda**
```
21h14.
A esteira está desligada, o estúdio está fechado.
Mas o celular acende:
"Oi, quanto é o plano anual?"

Faz a conta comigo (exemplo hipotético):
1 plano anual: R$ 4.800.
4 perguntas sem resposta por mês.
R$ 19.200 por mês.
R$ 230.400 por ano.

É o único peso que a sua academia perde
sem ninguém comemorar.

E não é falta de aluno interessado.
É falta de alguém respondendo às 21h14.

Agência te mostra alcance, curtida e seguidor novo.
A gente senta do seu lado e mostra outra conta:
quantas perguntas viraram matrícula.

O dinheiro não some no anúncio.
Some no silêncio.

Coragem para fazer diferente.

#ousadia #academia #studiodepilates #gestaodeacademia #inteligenciaartificial #atendimentowhatsapp
```

**Teste da Vaca Roxa:** para o scroll (balança com saldo negativo) ✓ · funciona no mudo, a conta anda slide a slide ✓ · dono de academia manda para outro ("faz essa conta com o seu plano") ✓ · sem logo: laranja + "Some no silêncio" ✓ · reforça "ao lado" (slide 7) ✓ · ideia única ✓ · assinatura ✓

---

## 5. Segunda 21/12 — Estático — "O cartão de Natal da agência"

- **Formato:** estático, 4:5
- **Pilar:** Anti agência · **Nicho:** clínica médica
- **Conceito:** a única coisa que a agência manda em dezembro é um cartão de boas festas lembrando a renovação do contrato.

**Cena-símbolo**
- Cena: mesa de consultório médico ao fim do dia: estetoscópio, receituário, xícara fria. No centro, um cartão de Natal brilhante, aberto, do lado de um envelope laranja. Atrás, um relatório impresso de 48 páginas com poeira e um celular com mensagens não lidas.
- Texto na cena (cartão): **"Boas festas! Seu contrato renova em janeiro."**
- Texto secundário (capa do relatório, pequeno): "Relatório de alcance · 48 páginas"
- Rodapé: faixa branca ("A gente senta do lado." em laranja escuro) com o símbolo, **"Agência manda cartão. A gente senta do lado."** e "feito por ousadIA".
- Prompt: *"Doctor's office desk at the end of the day, stethoscope, prescription pad, a cold cup of coffee, in the center a glossy open Christmas greeting card with gold foil stars and printed text in sharp focus "Boas festas! Seu contrato renova em janeiro.", an orange #FF4D00 envelope beside it, behind it a thick dusty printed report with the cover "Relatório de alcance · 48 páginas", a smartphone face up with unread chat notifications, warm late-afternoon window light, photorealistic, cinematic, dry satirical mood, subtle surreal touch, muted palette, orange only as accent, 35mm film grain, no real brands, no logos, no people, 4:5 aspect ratio. Leave the bottom 15% calm for a footer band."*

**Legenda**
```
Chegou o cartão.
Estrelinha dourada, papel brilhante.

"Boas festas!
Seu contrato renova em janeiro."

Foi a mensagem mais rápida que a agência mandou no ano.

Do lado, o relatório de 48 páginas que ninguém abriu.
Na tela, as mensagens de pacientes que ninguém respondeu.

O modelo é esse:
assina, recebe um PDF por mês e paga a fatura.
Quando algo não funciona, você descobre sozinho.

A gente não quer ser isso.

A gente senta do seu lado, olha as conversas reais,
ajusta toda semana e mostra o que virou agenda.
E só cresce se a sua clínica crescer.

Agência manda cartão.
A gente senta do lado.

Coragem para fazer diferente.

#ousadia #clinicamedica #marketingmedico #gestaodeclinica #inteligenciaartificial #empreendedorismo
```

**Teste da Vaca Roxa:** para o scroll (todo dono já recebeu esse cartão) ✓ · funciona no mudo e como meme de fim de ano ✓ · muito compartilhável entre médicos sócios ✓ · sem logo: a sátira da agência + o envelope laranja ✓ · reforça anti agência / "ao lado" ✓ · ideia única ✓ · assinatura ✓
**Cuidado CFM:** nada sobre resultado clínico; "pacientes" aparecem só como mensagens sem resposta.

---

## 6. Terça 22/12 — Carrossel — "A reunião de equipe"

- **Formato:** carrossel, 8 slides, 4:5
- **Pilar:** Time ao lado · **Nicho:** consultório odontológico
- **Conceito:** a dentista convoca a reunião de equipe e descobre que todos os crachás da mesa têm o mesmo nome: o dela. Na virada, a cadeira ao lado finalmente está ocupada.

**Slide 1 — Capa**
- Cena: sala de reunião com uma mesa longuíssima e doze cadeiras. Na cabeceira, uma dentista de jaleco, de costas ou fora de foco. Em cada cadeira vazia, um crachá de mesa.
- Texto na cena (quadro de vidro ao fundo): **"Reunião de equipe. Presentes: só você."**
- Prompt: *"Wide symmetrical shot of an absurdly long meeting table with twelve empty chairs, a dentist in a white coat sitting alone at the head of the table seen from behind, a small desk name card in front of every empty chair, a glass board in the back hand-written "Reunião de equipe. Presentes: só você.", cool natural window light, photorealistic, cinematic, surreal scale, muted palette, orange #FF4D00 accent on a single pen, no recognizable face, no real brands, 4:5 aspect ratio."*

**Slide 2 — Recepção**
- Cena: close da cadeira com crachá; o celular sobre a mesa vibra com notificações, o jaleco está pendurado no encosto.
- Texto na cena (crachá): **"Recepção: você. Entre um paciente e outro."**
- Prompt: *"Close-up of a meeting-table name card reading "Recepção: você. Entre um paciente e outro.", a smartphone next to it buzzing with a stack of chat notifications, a white dental coat hanging on the chair back, natural light, photorealistic, cinematic, shallow depth of field, 4:5 aspect ratio."*

**Slide 3 — Vendas**
- Cena: crachá ao lado de um orçamento impresso de tratamento, com post-it amarelado.
- Texto na cena (crachá): **"Vendas: você."** · (post-it): **"Ligar de volta (terça passada)"**
- Prompt: *"Close-up of a name card reading "Vendas: você." next to a printed dental treatment quote sheet, a faded sticky note on it reading "Ligar de volta (terça passada)", coffee ring stain, natural light, photorealistic, cinematic, muted palette, 4:5 aspect ratio."*

**Slide 4 — Financeiro**
- Cena: mesma mesa, agora à noite, só uma luminária acesa sobre a pilha de boletos e a calculadora.
- Texto na cena (crachá): **"Financeiro: você. Expediente começa às 23h."**
- Prompt: *"Same long meeting table at night, a single desk lamp lighting a pile of bills and an old calculator, a name card reading "Financeiro: você. Expediente começa às 23h.", wall clock blurred showing 23h, photorealistic, cinematic, moody, muted palette, 4:5 aspect ratio."*

**Slide 5 — Marketing**
- Cena: ring light tombado sobre a cadeira, celular no tripé ainda gravando.
- Texto na cena (crachá): **"Marketing: você. Gravando story no almoço."**
- Prompt: *"A ring light tipped over on a meeting chair, a phone on a small tripod still recording with a red dot, a half-eaten lunch box beside it, a name card reading "Marketing: você. Gravando story no almoço.", natural light, photorealistic, cinematic, deadpan humor, 4:5 aspect ratio."*

**Slide 6 — A cadeira da agência**
- Cena: a única cadeira com outro nome está vazia, com um paletó no encosto e um bilhete preso.
- Texto na cena (bilhete): **"Agência: volto no fim do mês."**
- Prompt: *"An empty meeting chair with a suit jacket draped over the back, a folded note taped to the table in front of it reading "Agência: volto no fim do mês.", the chair slightly pushed away from the table, dust in the light, photorealistic, cinematic, subtle surreal touch, muted palette, 4:5 aspect ratio."*

**Slide 7 — A virada**
- Cena: mesma mesa, de dia. A dentista continua na cabeceira, mas a cadeira ao lado dela está ocupada por alguém do time com notebook (sem rosto reconhecível). Sobre a mesa, um balão laranja de conversa com crachá; as outras cadeiras têm notebooks abertos.
- Texto na cena (crachá ao lado dela): **"Cadeira ao lado: ocupada."** · (crachá do balão): **"Nina SDR · Recepção"**
- Prompt: *"Same long meeting table in bright morning light, the dentist at the head of the table now has someone sitting right beside her with a laptop, both seen from behind or with no recognizable faces, a glowing orange #FF4D00 3D chat bubble sits on the table with a small badge reading "Nina SDR · Recepção", other chairs have open laptops, a name card in focus reading "Cadeira ao lado: ocupada.", warm hopeful mood, photorealistic, cinematic, 4:5 aspect ratio."*

**Slide 8 — Assinatura**
- Fundo laranja (o único da semana; "as cadeiras." em creme), símbolo, **"Você não precisa ocupar todas as cadeiras."** e "feito por ousadIA".

**Legenda**
```
Reunião de equipe.
Doze cadeiras.
Um crachá em cada uma.

Recepção: você.
Vendas: você.
Financeiro: você.
Marketing: você.

A única cadeira com outro nome está vazia.
"Agência: volto no fim do mês."

Enquanto você atende na cadeira do consultório,
o orçamento de ontem espera retorno,
o WhatsApp acumula mensagens
e o financeiro fica para as 23h.

Grande clínica tem time.
Consultório pequeno tem você.

A gente veio ocupar a cadeira ao lado:
a Nina SDR na recepção, 24 horas,
e gente de verdade pensando o seu consultório como se fosse nosso.

Você não precisa ocupar todas as cadeiras.

Coragem para fazer diferente.

#ousadia #odontologia #consultorioodontologico #gestaoodontologica #inteligenciaartificial #empreendedorismo
```

**Teste da Vaca Roxa:** para o scroll (a mesa gigante vazia) ✓ · funciona no mudo ✓ · todo dentista dono se vê e marca o colega ✓ · sem logo: "cadeira ao lado" é a palavra da marca ✓ · reforça "ao lado" no centro da piada ✓ · ideia única ✓ · assinatura ✓

---

## 7. Quarta 23/12 — Estático — "A meia de Natal"

- **Formato:** estático, 4:5
- **Pilar:** Portfólio (Agente de Cobrança) · **Nicho:** clínica de estética
- **Conceito:** a meia de Natal da recepção está cheia, mas de boletos vencidos que ninguém teve tempo (nem jeito) de cobrar.

**Cena-símbolo**
- Cena: recepção de clínica de estética decorada para o Natal. Uma meia de veludo laranja, pendurada na prateleira, transborda de boletos e carnês com carimbo "VENCIDO". Uma etiqueta de presente amarrada na meia.
- Texto na cena (etiqueta): **"Pendurado desde março."**
- Texto secundário (carimbo nos boletos): "VENCIDO"
- Rodapé: faixa creme ("Com educação." em laranja escuro) com o símbolo, **"A gente cobra por você. Com educação."** e "feito por ousadIA".
- Prompt: *"Aesthetic clinic reception decorated for Christmas, a single orange #FF4D00 velvet Christmas stocking hanging from a wooden shelf, overflowing with paper bills and payment booklets stamped "VENCIDO", some bills fallen on the floor, a handwritten gift tag tied to the stocking in sharp focus reading "Pendurado desde março.", soft natural window light, cozy but ironic mood, photorealistic, cinematic, subtle surreal touch, muted desaturated palette, orange only as the stocking accent, 35mm film grain, no real brands, no people, 4:5 aspect ratio. Leave the bottom 15% calm for a footer band."*

**Legenda**
```
A meia de Natal da recepção está cheia.

Não de presente.
De boleto.

A parcela de março.
O pacote de sessões que ficou pela metade.
O "pago semana que vem" de agosto.

Pendurado desde março.

Ninguém cobrou.
Não por descuido.
Porque cobrar dá trabalho, dá vergonha
e sempre tem uma cliente para atender primeiro.

Esse dinheiro já é seu.
Só não chegou.

O Agente de Cobrança faz esse papel:
lembra no dia certo, no tom da sua clínica,
com educação, sem constrangimento e sem você precisar mandar mensagem.

Agência te vende mais anúncio para trazer cliente nova.
A gente começa pelo dinheiro que já está na meia.

Coragem para fazer diferente.

#ousadia #clinicadeestetica #gestaofinanceira #cobranca #inteligenciaartificial #donodeclinica
```

**Teste da Vaca Roxa:** para o scroll (meia de Natal cheia de boleto; "pendurado" no duplo sentido) ✓ · funciona no mudo e como meme ✓ · dono manda para o sócio/financeiro ✓ · sem logo: meia laranja + tom de sócio ✓ · reforça time ao lado e anti pacote ✓ · ideia única, o único post de portfólio da semana ✓ · assinatura ✓
**Cuidado:** a piada é o processo de cobrança que não existe, nunca o cliente que deve; nada de expor ou ridicularizar quem está em atraso.

---

## Checklist de produção (Hudson)

1. Aprovar ou ajustar os 7 conceitos.
2. Gerar as cenas com os prompts (Reels em 9:16; carrosséis e estáticos em 4:5). Conferir se o texto em português saiu certo na imagem; se não sair, gere a cena sem texto que o Claude aplica na montagem.
3. Enviar as imagens e os vídeos para o Claude montar as assinaturas, as faixas dos estáticos e o agendamento no Buffer (12:00, horário de São Paulo).
