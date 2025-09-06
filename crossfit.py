import PySimpleGUI as sg


def tela1():

    layout = [


        [sg.Button('DIA 1', key='dia1'), sg.Button('DIA 2', key='dia2'),

         sg.Button('DIA 3', key='dia3'), sg.Button('DIA 4', key='dia4'), sg.Button('DIA 5', key='dia5'), sg.Button('DIA 6', key='dia6'), sg.Button('DIA 7', key='dia7'), sg.Button('DIA 8', key='dia8'), sg.Button('DIA 9', key='dia9'), sg.Button('DIA 10', key='dia10'), sg.Button('DIA 11', key='dia11'), sg.Button('DIA 12', key='dia12')],
        [sg.Button('DIA 13', key='dia13'), sg.Button('DIA 14', key='dia14'),

         sg.Button('DIA 15', key='dia15'), sg.Button('DIA 16', key='dia16'), sg.Button('DIA 17', key='dia17'), sg.Button('DIA 18', key='dia18'), sg.Button('DIA 19', key='dia19'), sg.Button('DIA 20', key='dia20'), sg.Button('DIA 21', key='dia21'), sg.Button('DIA 22', key='dia22'), sg.Button('DIA 23', key='dia23'), sg.Button('DIA 24', key='dia24')],

        [sg.Button('DIA 25', key='dia25'), sg.Button('DIA 26', key='dia26'),

         sg.Button('DIA 27', key='dia27'), sg.Button('DIA 28', key='dia28'), sg.Button('DIA 29', key='dia29'), sg.Button('DIA 30', key='dia30'), sg.Button('DIA 31', key='dia31'), sg.Button('DIA 32', key='dia32'), sg.Button('DIA 33', key='dia33'), sg.Button('DIA 34', key='dia34'), sg.Button('DIA 35', key='dia35'), sg.Button('DIA 36', key='dia36')],

        [sg.Button('DIA 37', key='dia37'), sg.Button('DIA 38', key='dia38'),

         sg.Button('DIA 39', key='dia39'), sg.Button('DIA 40', key='dia40'), sg.Button('DIA 41', key='dia41'), sg.Button('DIA 42', key='dia42'), sg.Button('DIA 43', key='dia43'), sg.Button('DIA 44', key='dia44'), sg.Button('DIA 45', key='dia45'), sg.Button('DIA 46', key='dia46'), sg.Button('DIA 47', key='dia47'), sg.Button('DIA 48', key='dia48')],

        [sg.Button('DIA 49', key='dia49'), sg.Button('DIA 50', key='dia50'),

         sg.Button('DIA 51', key='dia51'), sg.Button('DIA 52', key='dia52'), sg.Button('DIA 53', key='dia53'), sg.Button('DIA 54', key='dia54'), sg.Button('DIA 55', key='dia55'), sg.Button('DIA 56', key='dia56'), sg.Button('DIA 57', key='dia57'), sg.Button('DIA 58', key='dia58'), sg.Button('DIA 59', key='dia59'), sg.Button('DIA 60', key='dia60')],

        [sg.Button('DIA 61', key='dia61'), sg.Button('DIA 62', key='dia62'),

         sg.Button('DIA 63', key='dia63'), sg.Button('DIA 64', key='dia64'), sg.Button('DIA 65', key='dia65'), sg.Button('DIA 66', key='dia66'), sg.Button('DIA 67', key='dia67'), sg.Button('DIA 68', key='dia68'), sg.Button('DIA 69', key='dia69'), sg.Button('DIA 70', key='dia70'), sg.Button('DIA 71', key='dia71'), sg.Button('DIA 72', key='dia72')],

        [sg.Button('DIA 73', key='dia73'), sg.Button('DIA 74', key='dia74'),

         sg.Button('DIA 75', key='dia75'), sg.Button('DIA 76', key='dia76'), sg.Button('DIA 77', key='dia77'), sg.Button('DIA 78', key='dia78'), sg.Button('DIA 79', key='dia79'), sg.Button('DIA 80', key='dia80'), sg.Button('DIA 81', key='dia81'), sg.Button('DIA 82', key='dia82'), sg.Button('DIA 83', key='dia83'), sg.Button('DIA 84', key='dia84')],

        [sg.Button('DIA 85', key='dia85'), sg.Button('DIA 86', key='dia86'),

         sg.Button('DIA 87', key='dia87'), sg.Button('DIA 88', key='dia88'), sg.Button('DIA 89', key='dia89'), sg.Button('DIA 90', key='dia90'), sg.Button('DIA 91', key='dia91'), sg.Button('DIA 92', key='dia92'), sg.Button('DIA 93', key='dia93'), sg.Button('DIA 94', key='dia94'), sg.Button('DIA 95', key='dia95'), sg.Button('DIA 96', key='dia96')],

        [sg.Button('DIA 97', key='dia97'), sg.Button('DIA 98', key='dia98'),

         sg.Button('DIA 99', key='dia99'), sg.Button('DIA 100', key='dia100'), sg.Button('DIA 101', key='dia101'), sg.Button('DIA 102', key='dia102'), sg.Button('DIA 103', key='dia103'), sg.Button('DIA 104', key='dia104'), sg.Button('DIA 105', key='dia105'), sg.Button('DIA 106', key='dia106'), sg.Button('DIA 107', key='dia107'), sg.Button('DIA 108', key='dia108')],

        [sg.Button('DIA 109', key='dia109'), sg.Button('DIA 110', key='dia110'),

         sg.Button('DIA 111', key='dia111'), sg.Button('DIA 112', key='dia112'), sg.Button('DIA 113', key='dia113'), sg.Button('DIA 114', key='dia114'), sg.Button('DIA 115', key='dia115'), sg.Button('DIA 116', key='dia116'), sg.Button('DIA 117', key='dia117'), sg.Button('DIA 118', key='dia118'), sg.Button('DIA 119', key='dia119'), sg.Button('DIA 120', key='dia120')],

        [sg.Button('DIA 121', key='dia121'), sg.Button('DIA 122', key='dia122'),

         sg.Button('DIA 123', key='dia123'), sg.Button('DIA 124', key='dia124'), sg.Button('DIA 125', key='dia125'), sg.Button('DIA 126', key='dia126'), sg.Button('DIA 127', key='dia127'), sg.Button('DIA 128', key='dia128'), sg.Button('DIA 129', key='dia129'), sg.Button('DIA 130', key='dia130'), sg.Button('DIA 131', key='dia131'), sg.Button('DIA 132', key='dia132')],

        [sg.Button('DIA 133', key='dia133'), sg.Button('DIA 134', key='dia134'),

         sg.Button('DIA 135', key='dia135'), sg.Button('DIA 136', key='dia136'), sg.Button('DIA 137', key='dia137'), sg.Button('DIA 138', key='dia138'), sg.Button('DIA 139', key='dia139'), sg.Button('DIA 140', key='dia140'), sg.Button('DIA 141', key='dia141'), sg.Button('DIA 142', key='dia142'), sg.Button('DIA 143', key='dia143'), sg.Button('DIA 144', key='dia144')],

        [sg.Button('DIA 145', key='dia145'), sg.Button('DIA 146', key='dia146'),

         sg.Button('DIA 147', key='dia147'), sg.Button('DIA 148', key='dia148'), sg.Button('DIA 149', key='dia149'), sg.Button('DIA 150', key='dia150'), sg.Button('DIA 151', key='dia151'), sg.Button('DIA 152', key='dia152'), sg.Button('DIA 153', key='dia153'), sg.Button('DIA 154', key='dia154'), sg.Button('DIA 155', key='dia155'), sg.Button('DIA 156', key='dia156')],

        [sg.Button('DIA 157', key='dia157'), sg.Button('DIA 158', key='dia158'),

         sg.Button('DIA 159', key='dia159'), sg.Button('DIA 160', key='dia160'), sg.Button('DIA 161', key='dia161'), sg.Button('DIA 162', key='dia162'), sg.Button('DIA 163', key='dia163'), sg.Button('DIA 164', key='dia164'), sg.Button('DIA 165', key='dia165'), sg.Button('DIA 166', key='dia166'), sg.Button('DIA 167', key='dia167'), sg.Button('DIA 168', key='dia168')],

        [sg.Button('DIA 169', key='dia169'), sg.Button('DIA 170', key='dia170'),

         sg.Button('DIA 171', key='dia171'), sg.Button('DIA 172', key='dia172'), sg.Button('DIA 173', key='dia173'), sg.Button('DIA 174', key='dia174'), sg.Button('DIA 175', key='dia175'), sg.Button('DIA 176', key='dia176'), sg.Button('DIA 177', key='dia177'), sg.Button('DIA 178', key='dia178'), sg.Button('DIA 179', key='dia179'), sg.Button('DIA 180', key='dia180')],

        [sg.Button('DIA 181', key='dia181'), sg.Button('DIA 182', key='dia182'),

         sg.Button('DIA 183', key='dia183'), sg.Button('DIA 184', key='dia184'), sg.Button('DIA 185', key='dia185'), sg.Button('DIA 186', key='dia186'), sg.Button('DIA 187', key='dia187'), sg.Button('DIA 188', key='dia188'), sg.Button('DIA 189', key='dia189'), sg.Button('DIA 190', key='dia190'), sg.Button('DIA 191', key='dia191'), sg.Button('DIA 192', key='dia192')],

        [sg.Button('PRÓXIMO', key='proximo')]
    ]

    return sg.Window('CROSSFIT', layout=layout, size=(800, 700), finalize=True)


def tela2():

    layout = [


        [sg.Button('DIA 193', key='dia193'), sg.Button('DIA 194', key='dia194'),

         sg.Button('DIA 195', key='dia195'), sg.Button('DIA 196', key='dia196'), sg.Button('DIA 197', key='dia197'), sg.Button('DIA 198', key='dia198'), sg.Button('DIA 199', key='dia199'), sg.Button('DIA 200', key='dia200'), sg.Button('DIA 201', key='dia201'), sg.Button('DIA 202', key='dia202'), sg.Button('DIA 203', key='dia203'), sg.Button('DIA 204', key='dia204')],
        [sg.Button('DIA 205', key='dia205'), sg.Button('DIA 206', key='dia206'),

         sg.Button('DIA 207', key='dia207'), sg.Button('DIA 208', key='dia208'), sg.Button('DIA 209', key='dia209'), sg.Button('DIA 210', key='dia210'), sg.Button('DIA 211', key='dia211'), sg.Button('DIA 212', key='dia212'), sg.Button('DIA 213', key='dia213'), sg.Button('DIA 214', key='dia214'), sg.Button('DIA 215', key='dia215'), sg.Button('DIA 216', key='dia216')],

        [sg.Button('DIA 217', key='dia217'), sg.Button('DIA 218', key='dia218'),

         sg.Button('DIA 219', key='dia219'), sg.Button('DIA 220', key='dia220'), sg.Button('DIA 221', key='dia221'), sg.Button('DIA 222', key='dia222'), sg.Button('DIA 223', key='dia223'), sg.Button('DIA 224', key='dia224'), sg.Button('DIA 225', key='dia225'), sg.Button('DIA 226', key='dia226'), sg.Button('DIA 227', key='dia227'), sg.Button('DIA 228', key='dia228')],

        [sg.Button('DIA 229', key='dia229'), sg.Button('DIA 230', key='dia230'),

         sg.Button('DIA 231', key='dia231'), sg.Button('DIA 232', key='dia232'), sg.Button('DIA 233', key='dia233'), sg.Button('DIA 234', key='dia234'), sg.Button('DIA 235', key='dia235'), sg.Button('DIA 236', key='dia236'), sg.Button('DIA 237', key='dia237'), sg.Button('DIA 238', key='dia238'), sg.Button('DIA 239', key='dia239'), sg.Button('DIA 240', key='dia240')],

        [sg.Button('DIA 241', key='dia241'), sg.Button('DIA 242', key='dia242'),

         sg.Button('DIA 243', key='dia243'), sg.Button('DIA 244', key='dia244'), sg.Button('DIA 245', key='dia245'), sg.Button('DIA 246', key='dia246'), sg.Button('DIA 247', key='dia247'), sg.Button('DIA 248', key='dia248'), sg.Button('DIA 249', key='dia249'), sg.Button('DIA 250', key='dia250'), sg.Button('DIA 251', key='dia251'), sg.Button('DIA 252', key='dia252')],

        [sg.Button('DIA 253', key='dia253'), sg.Button('DIA 254', key='dia254'),

         sg.Button('DIA 255', key='dia255'), sg.Button('DIA 256', key='dia256'), sg.Button('DIA 257', key='dia257'), sg.Button('DIA 258', key='dia258'), sg.Button('DIA 259', key='dia259'), sg.Button('DIA 260', key='dia260'), sg.Button('DIA 261', key='dia261'), sg.Button('DIA 262', key='dia262'), sg.Button('DIA 263', key='dia263'), sg.Button('DIA 264', key='dia264')],

        [sg.Button('DIA 265', key='dia265'), sg.Button('DIA 266', key='dia266'),

         sg.Button('DIA 267', key='dia267'), sg.Button('DIA 268', key='dia268'), sg.Button('DIA 269', key='dia269'), sg.Button('DIA 270', key='dia270'), sg.Button('DIA 271', key='dia271'), sg.Button('DIA 272', key='dia272'), sg.Button('DIA 273', key='dia273'), sg.Button('DIA 274', key='dia274'), sg.Button('DIA 275', key='dia275'), sg.Button('DIA 276', key='dia276')],

        [sg.Button('DIA 277', key='dia277'), sg.Button('DIA 278', key='dia278'),

         sg.Button('DIA 279', key='dia279'), sg.Button('DIA 280', key='dia280'), sg.Button('DIA 281', key='dia281'), sg.Button('DIA 282', key='dia282'), sg.Button('DIA 283', key='dia283'), sg.Button('DIA 284', key='dia284'), sg.Button('DIA 285', key='dia285'), sg.Button('DIA 286', key='dia286'), sg.Button('DIA 287', key='dia287'), sg.Button('DIA 288', key='dia288')],

        [sg.Button('DIA 289', key='dia289'), sg.Button('DIA 290', key='dia290'),

         sg.Button('DIA 291', key='dia291'), sg.Button('DIA 292', key='dia292'), sg.Button('DIA 293', key='dia293'), sg.Button('DIA 294', key='dia294'), sg.Button('DIA 295', key='dia295'), sg.Button('DIA 296', key='dia296'), sg.Button('DIA 297', key='dia297'), sg.Button('DIA 298', key='dia298'), sg.Button('DIA 299', key='dia299'), sg.Button('DIA 300', key='dia300')],

        [sg.Button('DIA 301', key='dia301'), sg.Button('DIA 302', key='dia302'),

         sg.Button('DIA 303', key='dia303'), sg.Button('DIA 304', key='dia304'), sg.Button('DIA 305', key='dia305'), sg.Button('DIA 306', key='dia306'), sg.Button('DIA 307', key='dia307'), sg.Button('DIA 308', key='dia308'), sg.Button('DIA 309', key='dia309'), sg.Button('DIA 310', key='dia310'), sg.Button('DIA 311', key='dia311'), sg.Button('DIA 312', key='dia312')],

        [sg.Button('DIA 313', key='dia313'), sg.Button('DIA 314', key='dia314'),

         sg.Button('DIA 315', key='dia315'), sg.Button('DIA 316', key='dia316'), sg.Button('DIA 317', key='dia317'), sg.Button('DIA 318', key='dia318'), sg.Button('DIA 319', key='dia319'), sg.Button('DIA 320', key='dia320'), sg.Button('DIA 321', key='dia321'), sg.Button('DIA 322', key='dia322'), sg.Button('DIA 323', key='dia323'), sg.Button('DIA 324', key='dia324')],

        [sg.Button('DIA 325', key='dia325'), sg.Button('DIA 326', key='dia326'),

         sg.Button('DIA 327', key='dia327'), sg.Button('DIA 328', key='dia328'), sg.Button('DIA 329', key='dia329'), sg.Button('DIA 330', key='dia330'), sg.Button('DIA 331', key='dia331'), sg.Button('DIA 332', key='dia332'), sg.Button('DIA 333', key='dia333'), sg.Button('DIA 334', key='dia334'), sg.Button('DIA 335', key='dia335'), sg.Button('DIA 336', key='dia336')],

        [sg.Button('DIA 337', key='dia337'), sg.Button('DIA 338', key='dia338'),

         sg.Button('DIA 339', key='dia339'), sg.Button('DIA 340', key='dia340'), sg.Button('DIA 341', key='dia341'), sg.Button('DIA 342', key='dia342'), sg.Button('DIA 343', key='dia343'), sg.Button('DIA 344', key='dia344'), sg.Button('DIA 345', key='dia345'), sg.Button('DIA 346', key='dia346'), sg.Button('DIA 347', key='dia347'), sg.Button('DIA 348', key='dia348')],

        [sg.Button('DIA 349', key='dia349'), sg.Button('DIA 350', key='dia350'),

         sg.Button('DIA 351', key='dia351'), sg.Button('DIA 352', key='dia352'), sg.Button('DIA 353', key='dia353'), sg.Button('DIA 354', key='dia354'), sg.Button('DIA 355', key='dia355'), sg.Button('DIA 356', key='dia356'), sg.Button('DIA 357', key='dia357'), sg.Button('DIA 358', key='dia358'), sg.Button('DIA 359', key='dia359'), sg.Button('DIA 360', key='dia360')],

        [sg.Button('DIA 361', key='dia361'), sg.Button('DIA 362', key='dia362'),

         sg.Button('DIA 363', key='dia363'), sg.Button('DIA 364', key='dia364'), sg.Button('DIA 365', key='dia365'), sg.Button('DIA 366', key='dia366'), sg.Button('DIA 367', key='dia367'), sg.Button('DIA 368', key='dia368'), sg.Button('DIA 369', key='dia369'), sg.Button('DIA 370', key='dia370'), sg.Button('DIA 371', key='dia371'), sg.Button('DIA 372', key='dia372')],

        [sg.Button('DIA 373', key='dia373'), sg.Button('DIA 374', key='dia374'),

         sg.Button('DIA 375', key='dia375'), sg.Button('DIA 376', key='dia376'), sg.Button('DIA 377', key='dia377'), sg.Button('DIA 378', key='dia378'), sg.Button('DIA 379', key='dia379'), sg.Button('DIA 380', key='dia380'), sg.Button('DIA 381', key='dia381'), sg.Button('DIA 382', key='dia382'), sg.Button('DIA 383', key='dia383'), sg.Button('DIA 384', key='dia384')],

        [sg.Button('PRÓXIMO', key='proximo')],

        [sg.Button('VOLTAR', key='voltar')]
    ]

    return sg.Window('CROSSFIT 2', layout=layout, size=(800, 700), finalize=True)

def tela3():

    layout = [


        [sg.Button('DIA 385', key='dia385'), sg.Button('DIA 386', key='dia386'),

         sg.Button('DIA 387', key='dia387'), sg.Button('DIA 388', key='dia388'), sg.Button('DIA 389', key='dia389'), sg.Button('DIA 390', key='dia390'), sg.Button('DIA 391', key='dia391'), sg.Button('DIA 392', key='dia392'), sg.Button('DIA 393', key='dia393'), sg.Button('DIA 394', key='dia394'), sg.Button('DIA 395', key='dia395'), sg.Button('DIA 396', key='dia396')],
        [sg.Button('DIA 397', key='dia397'), sg.Button('DIA 398', key='dia398'),

         sg.Button('DIA 399', key='dia399'), sg.Button('DIA 400', key='dia400'), sg.Button('DIA 401', key='dia401'), sg.Button('DIA 402', key='dia402'), sg.Button('DIA 403', key='dia403'), sg.Button('DIA 404', key='dia404'), sg.Button('DIA 405', key='dia405'), sg.Button('DIA 406', key='dia406'), sg.Button('DIA 407', key='dia407'), sg.Button('DIA 408', key='dia408')],

        [sg.Button('DIA 409', key='dia409'), sg.Button('DIA 410', key='dia410'),

         sg.Button('DIA 411', key='dia411'), sg.Button('DIA 412', key='dia412'), sg.Button('DIA 413', key='dia413'), sg.Button('DIA 414', key='dia414'), sg.Button('DIA 415', key='dia415'), sg.Button('DIA 416', key='dia416'), sg.Button('DIA 417', key='dia417'), sg.Button('DIA 418', key='dia418'), sg.Button('DIA 419', key='dia419'), sg.Button('DIA 420', key='dia420')],

        [sg.Button('DIA 421', key='dia421'), sg.Button('DIA 422', key='dia422'),

         sg.Button('DIA 423', key='dia423'), sg.Button('DIA 424', key='dia424'), sg.Button('DIA 425', key='dia425'), sg.Button('DIA 426', key='dia426'), sg.Button('DIA 427', key='dia427'), sg.Button('DIA 428', key='dia428'), sg.Button('DIA 429', key='dia429'), sg.Button('DIA 430', key='dia430'), sg.Button('DIA 431', key='dia431'), sg.Button('DIA 432', key='dia432')],

        [sg.Button('DIA 433', key='dia433'), sg.Button('DIA 434', key='dia434'),

         sg.Button('DIA 435', key='dia435'), sg.Button('DIA 436', key='dia436'), sg.Button('DIA 437', key='dia437'), sg.Button('DIA 438', key='dia438'), sg.Button('DIA 439', key='dia439'), sg.Button('DIA 440', key='dia440'), sg.Button('DIA 441', key='dia441'), sg.Button('DIA 442', key='dia442'), sg.Button('DIA 443', key='dia443'), sg.Button('DIA 444', key='dia444')],

        [sg.Button('DIA 445', key='dia445'), sg.Button('DIA 446', key='dia446'),

         sg.Button('DIA 447', key='dia447'), sg.Button('DIA 448', key='dia448'), sg.Button('DIA 449', key='dia449'), sg.Button('DIA 450', key='dia450'), sg.Button('DIA 451', key='dia451'), sg.Button('DIA 452', key='dia452'), sg.Button('DIA 453', key='dia453'), sg.Button('DIA 454', key='dia454'), sg.Button('DIA 455', key='dia455'), sg.Button('DIA 456', key='dia456')],

        [sg.Button('DIA 457', key='dia457'), sg.Button('DIA 458', key='dia458'),

         sg.Button('DIA 459', key='dia459'), sg.Button('DIA 460', key='dia460'), sg.Button('DIA 461', key='dia461'), sg.Button('DIA 462', key='dia462'), sg.Button('DIA 463', key='dia463'), sg.Button('DIA 464', key='dia464'), sg.Button('DIA 465', key='dia465'), sg.Button('DIA 466', key='dia466'), sg.Button('DIA 467', key='dia467'), sg.Button('DIA 468', key='dia468')],

        [sg.Button('DIA 469', key='dia469'), sg.Button('DIA 470', key='dia470'),

         sg.Button('DIA 471', key='dia471'), sg.Button('DIA 472', key='dia472'), sg.Button('DIA 473', key='dia473'), sg.Button('DIA 474', key='dia474'), sg.Button('DIA 475', key='dia475'), sg.Button('DIA 476', key='dia476'), sg.Button('DIA 477', key='dia477'), sg.Button('DIA 478', key='dia478'), sg.Button('DIA 479', key='dia479'), sg.Button('DIA 480', key='dia480')],

        [sg.Button('DIA 481', key='dia481'), sg.Button('DIA 482', key='dia482'),

         sg.Button('DIA 483', key='dia483'), sg.Button('DIA 484', key='dia484'), sg.Button('DIA 485', key='dia485'), sg.Button('DIA 486', key='dia486'), sg.Button('DIA 487', key='dia487'), sg.Button('DIA 488', key='dia488'), sg.Button('DIA 489', key='dia489'), sg.Button('DIA 490', key='dia490'), sg.Button('DIA 491', key='dia491'), sg.Button('DIA 492', key='dia492')],

        [sg.Button('DIA 493', key='dia493'), sg.Button('DIA 494', key='dia494'),

         sg.Button('DIA 495', key='dia495'), sg.Button('DIA 496', key='dia496'), sg.Button('DIA 497', key='dia497'), sg.Button('DIA 498', key='dia498'), sg.Button('DIA 499', key='dia499'), sg.Button('DIA 500', key='dia500'), sg.Button('DIA 501', key='dia501'), sg.Button('DIA 502', key='dia502'), sg.Button('DIA 503', key='dia503'), sg.Button('DIA 504', key='dia504')],

        [sg.Button('DIA 505', key='dia505'), sg.Button('DIA 506', key='dia506'),

         sg.Button('DIA 507', key='dia507'), sg.Button('DIA 508', key='dia508'), sg.Button('DIA 509', key='dia509'), sg.Button('DIA 510', key='dia510'), sg.Button('DIA 511', key='dia511'), sg.Button('DIA 512', key='dia512'), sg.Button('DIA 513', key='dia513'), sg.Button('DIA 514', key='dia514'), sg.Button('DIA 515', key='dia515'), sg.Button('DIA 516', key='dia516')],

        [sg.Button('DIA 517', key='dia517'), sg.Button('DIA 518', key='dia518'),

         sg.Button('DIA 519', key='dia519'), sg.Button('DIA 520', key='dia520'), sg.Button('DIA 521', key='dia521'), sg.Button('DIA 522', key='dia522'), sg.Button('DIA 523', key='dia523'), sg.Button('DIA 524', key='dia524'), sg.Button('DIA 525', key='dia525'), sg.Button('DIA 526', key='dia526'), sg.Button('DIA 527', key='dia527'), sg.Button('DIA 528', key='dia528')],

        [sg.Button('DIA 529', key='dia529'), sg.Button('DIA 530', key='dia530'),

         sg.Button('DIA 531', key='dia531'), sg.Button('DIA 532', key='dia532'), sg.Button('DIA 533', key='dia533'), sg.Button('DIA 534', key='dia534'), sg.Button('DIA 535', key='dia535'), sg.Button('DIA 536', key='dia536'), sg.Button('DIA 537', key='dia537'), sg.Button('DIA 538', key='dia538'), sg.Button('DIA 539', key='dia539'), sg.Button('DIA 540', key='dia540')],

        [sg.Button('DIA 541', key='dia541'), sg.Button('DIA 542', key='dia542'),

         sg.Button('DIA 543', key='dia543'), sg.Button('DIA 544', key='dia544'), sg.Button('DIA 545', key='dia545'), sg.Button('DIA 546', key='dia546'), sg.Button('DIA 547', key='dia547'), sg.Button('DIA 548', key='dia548'), sg.Button('DIA 549', key='dia549'), sg.Button('DIA 550', key='dia550'), sg.Button('DIA 551', key='dia551'), sg.Button('DIA 552', key='dia552')],

        [sg.Button('DIA 553', key='dia553'), sg.Button('DIA 554', key='dia554'),

         sg.Button('DIA 555', key='dia555'), sg.Button('DIA 556', key='dia556'), sg.Button('DIA 557', key='dia557'), sg.Button('DIA 558', key='dia558'), sg.Button('DIA 559', key='dia559'), sg.Button('DIA 560', key='dia560'), sg.Button('DIA 561', key='dia562'), sg.Button('DIA 562', key='dia562'), sg.Button('DIA 563', key='dia563'), sg.Button('DIA 564', key='dia564')],

        [sg.Button('DIA 565', key='dia565'), sg.Button('DIA 566', key='dia566'),

         sg.Button('DIA 567', key='dia567'), sg.Button('DIA 568', key='dia568'), sg.Button('DIA 569', key='dia569'), sg.Button('DIA 570', key='dia570'), sg.Button('DIA 571', key='dia571'), sg.Button('DIA 572', key='dia572'), sg.Button('DIA 573', key='dia573'), sg.Button('DIA 574', key='dia574'), sg.Button('DIA 575', key='dia575'), sg.Button('DIA 576', key='dia576')],

        [sg.Button('PRÓXIMO', key='proximo')],

        [sg.Button('VOLTAR', key='voltar')]
    ]

    return sg.Window('CROSSFIT 3', layout=layout, size=(800, 700), finalize=True)


janela1, janela2, janela3 = tela1(), None, None


peso = ['squat snatch', 'kbs russo', 'squat clean',
        'kbs americano', 'back squats', 'shoulder press',
        'power snatch', 'kbs snatch', 'power clean',
        'kbs clean', 'front squats', 'push press', 'muscle snatch',
        'kb snatch', 'muscle clean', 'kb clean', 'muscle clean',
        'kb squat snatch', 'thruters', 'push jerk', 'hang squats snatch',
        'kb squats clean', 'hang squats clean', 'wall ball shot',
        'barbell front hack lunge', 'hang power snatch', 'hang power clean',
        'barbell back lunge', 'hang muscle snatch', 'hang muscle clean',
        'med ball clean', 'ovhs', 'hang clean and jerk', 'deadlifts',
        'clusters', 'plate lunge', 'SDHP']

gym = ['air squats', 'pull ups', 'push ups', 'box jumps', 'air squats jumps',
       'knees ups', 'hand release push ups', 'box jumps over', 'lunge',
       'knees to elbows', 'sprawl', 'toes to bar', 'burpee', 'bar muscle up',
       'HSPU', 'ring muscle up', 'wall walk', 'burpee box jumps', 'pistols',
       'sit-ups', 'burpee box jumps over', 'l-sit', 'rope climb', 'v-ups',
       'plate devil press']

cardio = ['run', 'single unders', 'ladder', 'steps', 'plate run',
          'plate ladder', 'double unders', 'box seteps ups', 'farmers carry run', 'farmers carry ladder',
          'box steps over', 'med ball run', 'med ball ladder']


while True:

    window, event, values = sg.read_all_windows()
    if window == janela1 and event == sg.WIN_CLOSED:
        break

    if window == janela2 and event == sg.WIN_CLOSED:
        break

    if window == janela3 and event == sg.WIN_CLOSED:
        break

    if window == janela1 and event == 'dia1':

        sg.popup('WOD 1', [peso[0]], [gym[0]])

    if window == janela1 and event == 'dia2':

        sg.popup('WOD 2', [peso[1]], [gym[1]], cardio[0])

    if window == janela1 and event == 'dia3':

        sg.popup('WOD 3', [peso[2]], gym[2], [gym[3]], cardio[1])

    if window == janela1 and event == 'dia4':

        sg.popup('WOD 4', [peso[3]], [gym[4]])

    if window == janela1 and event == 'dia5':

        sg.popup('WOD 5', [peso[4]], [gym[5]], cardio[2])

    if window == janela1 and event == 'dia6':

        sg.popup('WOD 6', [peso[5]], gym[6], [gym[7]], cardio[3])

    if window == janela1 and event == 'dia7':

        sg.popup('WOD 7', [peso[6]], [gym[8]])

    if window == janela1 and event == 'dia8':

        sg.popup('WOD 8', [peso[7]], [gym[9]], cardio[4])

    if window == janela1 and event == 'dia9':

        sg.popup('WOD 9', [peso[8]], gym[10], [gym[11]], cardio[5])

    # 2 ELEMENTOS
    if window == janela1 and event == 'dia10':

        sg.popup('WOD 10', [peso[9]], [gym[12]])

    # 3 ELEMENTOS
    if window == janela1 and event == 'dia11':

        sg.popup('WOD 11', [peso[10]], [gym[13]], cardio[6])

    # 4 ELEMENTOS
    if window == janela1 and event == 'dia12':

        sg.popup('WOD 12', [peso[11]], gym[14], [gym[15]], cardio[7])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS

    # 2 ELEMENTOS
    if window == janela1 and event == 'dia13':

        sg.popup('WOD 13', [peso[12]], [gym[16]])

     # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS

    # 3 ELEMENTOS
    if window == janela1 and event == 'dia14':

        sg.popup('WOD 14', [peso[13]], [gym[17]], cardio[8])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS

    # 4 ELEMENTOS
    if window == janela1 and event == 'dia15':

        sg.popup('WOD 15', [peso[14]], gym[18], [gym[19]], cardio[9])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS

    # 2 ELEMENTOS
    if window == janela1 and event == 'dia16':

        sg.popup('WOD 16', [peso[15]], [gym[20]])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS

    # 3 ELEMENTOS
    if window == janela1 and event == 'dia17':

        sg.popup('WOD 17', [peso[16]], [gym[21]], cardio[10])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS

    # 4 ELEMENTOS
    if window == janela1 and event == 'dia18':

        sg.popup('WOD 18', [peso[17]], gym[22], [gym[23]], cardio[11])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS

    # 2 ELEMENTOS
    if window == janela1 and event == 'dia19':

        sg.popup('WOD 19', [peso[18]], [gym[24]])

    # 3 ELEMENTOS
    if window == janela1 and event == 'dia20':

        sg.popup('WOD 20', [peso[19]], [gym[0]], cardio[10])

    # PESO = 36 ELEMENTOS, GYM = 23 ELEMENTOS, CARDIO = 10 ELEMENTOS

    # 4 ELEMENTOS
    if window == janela1 and event == 'dia21':

        sg.popup('WOD 21', [peso[20]], gym[1], [gym[2]], cardio[0])

    # 2 ELEMENTOS
    if window == janela1 and event == 'dia22':

        sg.popup('WOD 22', [peso[21]], [gym[3]])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia23':

        sg.popup('WOD 23', [peso[22]], [gym[4]], cardio[1])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS

    # 4 ELEMENTOS
    if window == janela1 and event == 'dia24':

        sg.popup('WOD 24', [peso[23]], gym[5], [gym[6]], cardio[2])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia25':

        sg.popup('WOD 25', [peso[24]], [gym[7]])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia26':

        sg.popup('WOD 26', [peso[25]], [gym[8]], cardio[3])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia27':

        sg.popup('WOD 27', [peso[26]], gym[9], [gym[10]], cardio[4])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia28':

        sg.popup('WOD 28', [peso[27]], [gym[11]])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia29':

        sg.popup('WOD 29', [peso[28]], [gym[12]], cardio[5])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia30':

        sg.popup('WOD 30', [peso[29]], gym[13], [gym[14]], cardio[6])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia31':

        sg.popup('WOD 31', [peso[30]], [gym[15]])

    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia32':

        sg.popup('WOD 32', [peso[31]], [gym[16]], cardio[7])

    # A TÉ O BOTÃO 36
    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia33':

        sg.popup('WOD 33', [peso[32]], gym[17], [gym[18]], cardio[8])

    # ATÉ O BOTÃO 48
    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia34':

        sg.popup('WOD 34', [peso[33]], [gym[19]])

    # ATÉ O BOTÃO 48
    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia35':

        sg.popup('WOD 35', [peso[34]], [gym[20]], cardio[9])

    # ATÉ O BOTÃO 48
    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia36':

        sg.popup('WOD 36', [peso[35]], gym[21], [gym[22]], cardio[9])

    # ATÉ O BOTÃO 48
    # PESO = 37 ELEMENTOS, GYM = 25 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia37':

        sg.popup('WOD 37', [peso[36]], [gym[23]])

    # ATÉ O BOTÃO 48
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia38':

        sg.popup('WOD 38', [peso[15]], [gym[24]], cardio[10])

    # ATÉ O BOTÃO 48
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia39':

        sg.popup('WOD 39', [peso[0]], gym[15], [gym[0]], cardio[11])

    # ATÉ O BOTÃO 48
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia40':

        sg.popup('WOD 40', [peso[1]], [gym[1]])

    # ATÉ O BOTÃO 48
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia41':

        sg.popup('WOD 41', [peso[2]], [gym[2]], cardio[11])

    # ATÉ O BOTÃO 48
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia42':

        sg.popup('WOD 42', [peso[3]], gym[3], [gym[4]], cardio[0])

    # ATÉ O BOTÃO 48
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia43':

        sg.popup('WOD 43', [peso[4]], [gym[5]])

    # ATÉ O BOTÃO 48
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia44':

        sg.popup('WOD 44', [peso[5]], [gym[6]], cardio[1])

    # ATÉ O BOTÃO 48
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia45':

        sg.popup('WOD 45', [peso[6]], gym[7], [gym[8]], cardio[2])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia46':

        sg.popup('WOD 46', [peso[7]], [gym[9]])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia47':

        sg.popup('WOD 47', [peso[8]], [gym[10]], cardio[3])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia48':

        sg.popup('WOD 48', [peso[9]], gym[11], [gym[12]], cardio[4])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia49':

        sg.popup('WOD 49', [peso[10]], [gym[13]])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia50':

        sg.popup('WOD 50', [peso[11]], [gym[14]], cardio[5])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia51':

        sg.popup('WOD 51', [peso[12]], gym[15], [gym[16]], cardio[6])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia52':

        sg.popup('WOD 52', [peso[13]], [gym[17]])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia53':

        sg.popup('WOD 53', [peso[14]], [gym[18]], cardio[7])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia54':

        sg.popup('WOD 54', [peso[15]], gym[19], [gym[20]], cardio[8])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia55':

        sg.popup('WOD 55', [peso[16]], [gym[21]])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia56':

        sg.popup('WOD 56', [peso[17]], [gym[22]], cardio[9])

    # ATÉ O BOTÃO 60
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia57':

        sg.popup('WOD 57', [peso[18]], gym[23], [gym[24]], cardio[10])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia58':

        sg.popup('WOD 58', [peso[19]], [gym[0]])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia59':

        sg.popup('WOD 59', [peso[20]], [gym[1]], cardio[11])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia60':

        sg.popup('WOD 60', [peso[21]], gym[2], [gym[3]], cardio[0])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia61':

        sg.popup('WOD 61', [peso[22]], [gym[4]])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia62':

        sg.popup('WOD 62', [peso[23]], [gym[5]], cardio[1])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia63':

        sg.popup('WOD 63', [peso[24]], gym[6], [gym[7]], cardio[2])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia64':

        sg.popup('WOD 64', [peso[25]], [gym[8]])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia65':

        sg.popup('WOD 65', [peso[26]], [gym[9]], cardio[3])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia66':

        sg.popup('WOD 66', [peso[27]], gym[10], [gym[11]], cardio[4])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia67':

        sg.popup('WOD 67', [peso[28]], [gym[12]])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia68':

        sg.popup('WOD 68', [peso[29]], [gym[13]], cardio[5])

    # ATÉ O BOTÃO 72
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia69':

        sg.popup('WOD 69', [peso[30]], gym[14], [gym[15]], cardio[6])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia70':

        sg.popup('WOD 70', [peso[31]], [gym[16]])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia71':

        sg.popup('WOD 71', [peso[32]], [gym[17]], cardio[7])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia72':

        sg.popup('WOD 72', [peso[33]], gym[18], [gym[19]], cardio[8])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia73':

        sg.popup('WOD 73', [peso[34]], [gym[20]])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia74':

        sg.popup('WOD 74', [peso[35]], [gym[21]], cardio[9])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia75':

        sg.popup('WOD 75', [peso[36]], gym[22], [gym[23]], cardio[10])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia76':

        sg.popup('WOD 76', [peso[0]], [gym[24]])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia77':

        sg.popup('WOD 77', [peso[1]], [gym[0]], cardio[11])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia78':

        sg.popup('WOD 78', [peso[2]], gym[1], [gym[2]], cardio[0])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia79':

        sg.popup('WOD 79', [peso[3]], [gym[3]])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia80':

        sg.popup('WOD 80', [peso[4]], [gym[4]], cardio[1])

    # ATÉ O BOTÃO 84
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia81':

        sg.popup('WOD 81', [peso[5]], gym[5], [gym[6]], cardio[2])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia82':

        sg.popup('WOD 82', [peso[6]], [gym[7]])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia83':

        sg.popup('WOD 83', [peso[7]], [gym[8]], cardio[3])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia84':

        sg.popup('WOD 84', [peso[8]], gym[9], [gym[10]], cardio[4])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia85':

        sg.popup('WOD 85', [peso[9]], [gym[11]])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia86':

        sg.popup('WOD 86', [peso[10]], [gym[12]], cardio[5])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia87':

        sg.popup('WOD 87', [peso[11]], gym[13], [gym[14]], cardio[6])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia88':

        sg.popup('WOD 88', [peso[12]], [gym[14]])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia89':

        sg.popup('WOD 89', [peso[13]], [gym[15]], cardio[7])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia90':

        sg.popup('WOD 90', [peso[14]], gym[16], [gym[17]], cardio[8])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia91':

        sg.popup('WOD 91', [peso[15]], [gym[18]])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia92':

        sg.popup('WOD 92', [peso[16]], [gym[19]], cardio[9])

    # ATÉ O BOTÃO 96
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia93':

        sg.popup('WOD 93', [peso[17]], gym[20], [gym[21]], cardio[10])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia94':

        sg.popup('WOD 94', [peso[18]], [gym[22]])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia95':

        sg.popup('WOD 95', [peso[19]], [gym[23]], cardio[11])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia96':

        sg.popup('WOD 96', [peso[20]], gym[24], [gym[0]], cardio[0])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia97':

        sg.popup('WOD 97', [peso[21]], [gym[1]])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia98':

        sg.popup('WOD 98', [peso[22]], [gym[2]], cardio[1])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia99':

        sg.popup('WOD 99', [peso[23]], gym[3], [gym[4]], cardio[2])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia100':

        sg.popup('WOD 100', [peso[24]], [gym[4]])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia101':

        sg.popup('WOD 101', [peso[25]], [gym[5]], cardio[3])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia102':

        sg.popup('WOD 102', [peso[26]], gym[6], [gym[7]], cardio[4])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia103':

        sg.popup('WOD 103', [peso[27]], [gym[8]])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia104':

        sg.popup('WOD 104', [peso[28]], [gym[9]], cardio[5])

    # ATÉ O BOTÃO 108
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia105':

        sg.popup('WOD 105', [peso[29]], gym[10], [gym[11]], cardio[6])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia106':

        sg.popup('WOD 106', [peso[30]], [gym[12]])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia107':

        sg.popup('WOD 107', [peso[31]], [gym[13]], cardio[7])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia108':

        sg.popup('WOD 108', [peso[32]], gym[14], [gym[15]], cardio[8])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia109':

        sg.popup('WOD 109', [peso[33]], [gym[16]])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia110':

        sg.popup('WOD 110', [peso[34]], [gym[17]], cardio[9])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia111':

        sg.popup('WOD 111', [peso[35]], gym[18], [gym[19]], cardio[10])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia112':

        sg.popup('WOD 112', [peso[36]], [gym[20]])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia113':

        sg.popup('WOD 113', [peso[0]], [gym[21]], cardio[11])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia114':

        sg.popup('WOD 114', [peso[1]], gym[22], [gym[23]], cardio[0])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia115':

        sg.popup('WOD 115', [peso[2]], [gym[24]])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia116':

        sg.popup('WOD 116', [peso[3]], [gym[0]], cardio[1])

    # ATÉ O BOTÃO 120
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia117':

        sg.popup('WOD 117', [peso[4]], gym[1], [gym[2]], cardio[2])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia118':

        sg.popup('WOD 118', [peso[5]], [gym[3]])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia119':

        sg.popup('WOD 119', [peso[6]], [gym[4]], cardio[3])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia120':

        sg.popup('WOD 120', [peso[7]], gym[5], [gym[6]], cardio[4])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia121':

        sg.popup('WOD 121', [peso[8]], [gym[7]])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia122':

        sg.popup('WOD 122', [peso[9]], [gym[8]], cardio[5])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia123':

        sg.popup('WOD 123', [peso[10]], gym[9], [gym[10]], cardio[6])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia124':

        sg.popup('WOD 124', [peso[11]], [gym[11]])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia125':

        sg.popup('WOD 125', [peso[12]], [gym[12]], cardio[7])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia126':

        sg.popup('WOD 126', [peso[13]], gym[13], [gym[14]], cardio[8])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia127':

        sg.popup('WOD 127', [peso[14]], [gym[15]])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia128':

        sg.popup('WOD 128', [peso[15]], [gym[16]], cardio[9])

    # ATÉ O BOTÃO 132
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia129':

        sg.popup('WOD 129', [peso[16]], gym[17], [gym[18]], cardio[10])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia130':

        sg.popup('WOD 130', [peso[17]], [gym[19]])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia131':

        sg.popup('WOD 131', [peso[18]], [gym[20]], cardio[11])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia132':

        sg.popup('WOD 132', [peso[19]], gym[21], [gym[22]], cardio[0])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia133':

        sg.popup('WOD 133', [peso[20]], [gym[23]])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia134':

        sg.popup('WOD 134', [peso[21]], [gym[24]], cardio[1])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia135':

        sg.popup('WOD 135', [peso[22]], gym[0], [gym[1]], cardio[2])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia136':

        sg.popup('WOD 136', [peso[23]], [gym[3]])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia137':

        sg.popup('WOD 137', [peso[24]], [gym[4]], cardio[3])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia138':

        sg.popup('WOD 138', [peso[25]], gym[5], [gym[6]], cardio[4])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia139':

        sg.popup('WOD 139', [peso[26]], [gym[7]])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia140':

        sg.popup('WOD 140', [peso[27]], [gym[8]], cardio[5])

    # ATÉ O BOTÃO 144
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia141':

        sg.popup('WOD 141', [peso[28]], gym[9], [gym[10]], cardio[6])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia142':

        sg.popup('WOD 142', [peso[29]], [gym[11]])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia143':

        sg.popup('WOD 143', [peso[30]], [gym[12]], cardio[7])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia144':

        sg.popup('WOD 144', [peso[31]], gym[13], [gym[14]], cardio[8])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia145':

        sg.popup('WOD 145', [peso[32]], [gym[15]])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia146':

        sg.popup('WOD 146', [peso[33]], [gym[16]], cardio[9])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia147':

        sg.popup('WOD 147', [peso[34]], gym[17], [gym[18]], cardio[10])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia148':

        sg.popup('WOD 148', [peso[35]], [gym[19]])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia149':

        sg.popup('WOD 149', [peso[36]], [gym[20]], cardio[11])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia150':

        sg.popup('WOD 150', [peso[0]], gym[21], [gym[22]], cardio[0])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia151':

        sg.popup('WOD 151', [peso[1]], [gym[22]])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia152':

        sg.popup('WOD 152', [peso[2]], [gym[23]], cardio[1])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia153':

        sg.popup('WOD 153', [peso[3]], gym[24], [gym[0]], cardio[2])

    # ATÉ O BOTÃO 156
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia154':

        sg.popup('WOD 154', [peso[4]], [gym[0]])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia155':

        sg.popup('WOD 155', [peso[5]], [gym[1]], cardio[3])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia156':

        sg.popup('WOD 156', [peso[6]], gym[2], [gym[3]], cardio[4])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia157':

        sg.popup('WOD 157', [peso[7]], [gym[4]])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia158':

        sg.popup('WOD 158', [peso[8]], [gym[5]], cardio[5])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia159':

        sg.popup('WOD 159', [peso[9]], gym[6], [gym[7]], cardio[6])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia160':

        sg.popup('WOD 160', [peso[10]], [gym[8]])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia161':

        sg.popup('WOD 161', [peso[11]], [gym[9]], cardio[7])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia162':

        sg.popup('WOD 162', [peso[12]], gym[10], [gym[11]], cardio[8])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia163':

        sg.popup('WOD 163', [peso[13]], [gym[12]])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia164':

        sg.popup('WOD 164', [peso[14]], [gym[13]], cardio[9])

    # ATÉ O BOTÃO 168
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia165':

        sg.popup('WOD 165', [peso[15]], gym[14], [gym[15]], cardio[10])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia166':

        sg.popup('WOD 166', [peso[16]], [gym[16]])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia167':

        sg.popup('WOD 167', [peso[17]], [gym[17]], cardio[11])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia168':

        sg.popup('WOD 168', [peso[18]], gym[18], [gym[19]], cardio[0])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia169':

        sg.popup('WOD 169', [peso[19]], [gym[20]])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia170':

        sg.popup('WOD 170', [peso[20]], [gym[21]], cardio[1])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia171':

        sg.popup('WOD 171', [peso[21]], gym[22], [gym[23]], cardio[2])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia172':

        sg.popup('WOD 172', [peso[22]], [gym[24]])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia173':

        sg.popup('WOD 173', [peso[23]], [gym[0]], cardio[3])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia174':

        sg.popup('WOD 174', [peso[22]], gym[1], [gym[2]], cardio[4])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia175':

        sg.popup('WOD 175', [peso[23]], [gym[3]])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia176':

        sg.popup('WOD 176', [peso[24]], [gym[4]], cardio[5])

    # ATÉ O BOTÃO 180
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia177':

        sg.popup('WOD 177', [peso[25]], gym[5], [gym[6]], cardio[6])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia178':

        sg.popup('WOD 178', [peso[26]], [gym[7]])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia179':

        sg.popup('WOD 179', [peso[27]], [gym[8]], cardio[7])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia180':

        sg.popup('WOD 180', [peso[28]], gym[9], [gym[10]], cardio[8])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia181':

        sg.popup('WOD 181', [peso[29]], [gym[11]])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia182':

        sg.popup('WOD 182', [peso[30]], [gym[12]], cardio[9])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia183':

        sg.popup('WOD 183', [peso[31]], gym[13], [gym[14]], cardio[10])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia184':

        sg.popup('WOD 184', [peso[32]], [gym[15]])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia185':

        sg.popup('WOD 185', [peso[33]], [gym[16]], cardio[11])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia186':

        sg.popup('WOD 186', [peso[34]], gym[17], [gym[18]], cardio[0])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia187':

        sg.popup('WOD 187', [peso[35]], [gym[19]])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia188':

        sg.popup('WOD 188', [peso[36]], [gym[20]], cardio[1])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia189':

        sg.popup('WOD 189', [peso[0]], gym[21], [gym[22]], cardio[2])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela1 and event == 'dia190':

        sg.popup('WOD 190', [peso[1]], [gym[23]])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela1 and event == 'dia191':

        sg.popup('WOD 191', [peso[2]], [gym[24]], cardio[3])

    # ATÉ O BOTÃO 192
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela1 and event == 'dia192':

        sg.popup('WOD 192', [peso[3]], gym[0], [gym[1]], cardio[4])

    if window == janela1 and event == 'proximo':

        janela2 = tela2()
        janela1.hide()

    if window == janela2 and event == 'voltar':
        janela2.hide()
        janela1.un_hide()

    # C R O S S F I T 2--------------------------------------

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia193':

        sg.popup('WOD 193', [peso[4]], [gym[2]])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia194':

        sg.popup('WOD 194', [peso[5]], [gym[3]], cardio[5])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia195':

        sg.popup('WOD 195', [peso[6]], gym[4], [gym[5]], cardio[6])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia196':

        sg.popup('WOD 196', [peso[7]], [gym[6]])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia197':

        sg.popup('WOD 197', [peso[8]], [gym[7]], cardio[7])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia198':

        sg.popup('WOD 198', [peso[9]], gym[8], [gym[9]], cardio[8])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia199':

        sg.popup('WOD 199', [peso[10]], [gym[10]])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia200':

        sg.popup('WOD 200', [peso[11]], [gym[11]], cardio[9])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia201':

        sg.popup('WOD 201', [peso[12]], gym[12], [gym[13]], cardio[10])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia202':

        sg.popup('WOD 202', [peso[13]], [gym[14]])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia203':

        sg.popup('WOD 203', [peso[14]], [gym[15]], cardio[11])

    # ATÉ O BOTÃO 204
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia204':

        sg.popup('WOD 204', [peso[15]], gym[16], [gym[17]], cardio[0])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia205':

        sg.popup('WOD 205', [peso[16]], [gym[18]])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia206':

        sg.popup('WOD 206', [peso[17]], [gym[19]], cardio[1])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia207':

        sg.popup('WOD 207', [peso[18]], gym[20], [gym[21]], cardio[2])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia208':

        sg.popup('WOD 208', [peso[19]], [gym[22]])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia209':

        sg.popup('WOD 209', [peso[20]], [gym[23]], cardio[3])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia210':

        sg.popup('WOD 210', [peso[21]], gym[24], [gym[0]], cardio[4])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia211':

        sg.popup('WOD 211', [peso[22]], [gym[1]])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia212':

        sg.popup('WOD 212', [peso[23]], [gym[2]], cardio[5])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia213':

        sg.popup('WOD 213', [peso[24]], gym[3], [gym[4]], cardio[6])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia214':

        sg.popup('WOD 214', [peso[25]], [gym[5]])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia215':

        sg.popup('WOD 215', [peso[26]], [gym[6]], cardio[7])

    # ATÉ O BOTÃO 216
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia216':

        sg.popup('WOD 216', [peso[27]], gym[7], [gym[8]], cardio[8])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia217':

        sg.popup('WOD 217', [peso[28]], [gym[9]])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 11 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia218':

        sg.popup('WOD 218', [peso[29]], [gym[10]], cardio[9])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia219':

        sg.popup('WOD 219', [peso[30]], gym[11], [gym[12]], cardio[10])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia220':

        sg.popup('WOD 220', [peso[31]], [gym[13]])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia221':

        sg.popup('WOD 221', [peso[32]], [gym[14]], cardio[11])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia222':

        sg.popup('WOD 222', [peso[33]], gym[15], [gym[16]], cardio[12])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia223':

        sg.popup('WOD 223', [peso[34]], [gym[17]])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia224':

        sg.popup('WOD 224', [peso[35]], [gym[18]], cardio[0])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia225':

        sg.popup('WOD 225', [peso[36]], gym[19], [gym[20]], cardio[1])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia226':

        sg.popup('WOD 226', [peso[0]], [gym[21]])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia227':

        sg.popup('WOD 227', [peso[1]], [gym[22]], cardio[2])

    # ATÉ O BOTÃO 228
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia228':

        sg.popup('WOD 228', [peso[2]], gym[23], [gym[24]], cardio[3])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia229':

        sg.popup('WOD 229', [peso[3]], [gym[0]])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia230':

        sg.popup('WOD 230', [peso[4]], [gym[1]], cardio[4])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia231':

        sg.popup('WOD 231', [peso[5]], gym[2], [gym[3]], cardio[5])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia232':

        sg.popup('WOD 232', [peso[6]], [gym[4]])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia233':

        sg.popup('WOD 233', [peso[7]], [gym[5]], cardio[6])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia234':

        sg.popup('WOD 234', [peso[8]], gym[6], [gym[7]], cardio[7])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia235':

        sg.popup('WOD 235', [peso[9]], [gym[8]])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia236':

        sg.popup('WOD 236', [peso[10]], [gym[9]], cardio[8])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia237':

        sg.popup('WOD 237', [peso[11]], gym[10], [gym[11]], cardio[9])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia238':

        sg.popup('WOD 238', [peso[12]], [gym[12]])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia239':

        sg.popup('WOD 239', [peso[13]], [gym[13]], cardio[10])

    # ATÉ O BOTÃO 240
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia240':

        sg.popup('WOD 240', [peso[14]], gym[14], [gym[15]], cardio[12])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia241':

        sg.popup('WOD 241', [peso[15]], [gym[16]])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia242':

        sg.popup('WOD 242', [peso[16]], [gym[17]], cardio[0])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia243':

        sg.popup('WOD 243', [peso[17]], gym[18], [gym[19]], cardio[1])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia244':

        sg.popup('WOD 244', [peso[18]], [gym[20]])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia245':

        sg.popup('WOD 245', [peso[19]], [gym[21]], cardio[2])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia246':

        sg.popup('WOD 246', [peso[20]], gym[22], [gym[23]], cardio[3])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia247':

        sg.popup('WOD 247', [peso[21]], [gym[24]])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia248':

        sg.popup('WOD 248', [peso[22]], [gym[0]], cardio[4])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia249':

        sg.popup('WOD 249', [peso[23]], gym[1], [gym[2]], cardio[5])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia250':

        sg.popup('WOD 250', [peso[24]], [gym[4]])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia251':

        sg.popup('WOD 251', [peso[25]], [gym[5]], cardio[6])

    # ATÉ O BOTÃO 252
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia252':

        sg.popup('WOD 252', [peso[26]], gym[6], [gym[7]], cardio[7])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia253':

        sg.popup('WOD 253', [peso[27]], [gym[8]])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia254':

        sg.popup('WOD 254', [peso[28]], [gym[9]], cardio[8])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia255':

        sg.popup('WOD 255', [peso[29]], gym[10], [gym[11]], cardio[9])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia256':

        sg.popup('WOD 256', [peso[30]], [gym[12]])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia257':

        sg.popup('WOD 257', [peso[31]], [gym[13]], cardio[10])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia258':

        sg.popup('WOD 258', [peso[32]], gym[14], [gym[15]], cardio[11])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia259':

        sg.popup('WOD 259', [peso[33]], [gym[16]])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia260':

        sg.popup('WOD 260', [peso[34]], [gym[17]], cardio[12])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia261':

        sg.popup('WOD 261', [peso[35]], gym[18], [gym[19]], cardio[0])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia262':

        sg.popup('WOD 262', [peso[36]], [gym[20]])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia263':

        sg.popup('WOD 263', [peso[0]], [gym[21]], cardio[1])

    # ATÉ O BOTÃO 264
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia264':

        sg.popup('WOD 264', [peso[1]], gym[22], [gym[23]], cardio[2])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia265':

        sg.popup('WOD 265', [peso[2]], [gym[24]])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia266':

        sg.popup('WOD 266', [peso[3]], [gym[0]], cardio[3])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia267':

        sg.popup('WOD 267', [peso[4]], gym[1], [gym[2]], cardio[4])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia268':

        sg.popup('WOD 268', [peso[5]], [gym[3]])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia269':

        sg.popup('WOD 269', [peso[6]], [gym[4]], cardio[5])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia270':

        sg.popup('WOD 270', [peso[7]], gym[5], [gym[6]], cardio[6])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia271':

        sg.popup('WOD 271', [peso[8]], [gym[7]])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia272':

        sg.popup('WOD 272', [peso[9]], [gym[8]], cardio[7])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia273':

        sg.popup('WOD 273', [peso[10]], gym[9], [gym[10]], cardio[8])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia274':

        sg.popup('WOD 274', [peso[11]], [gym[11]])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia275':

        sg.popup('WOD 275', [peso[12]], [gym[12]], cardio[9])

    # ATÉ O BOTÃO 276
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia276':

        sg.popup('WOD 276', [peso[13]], gym[13], [gym[14]], cardio[10])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia277':

        sg.popup('WOD 277', [peso[14]], [gym[15]])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia278':

        sg.popup('WOD 278', [peso[15]], [gym[16]], cardio[11])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia279':

        sg.popup('WOD 279', [peso[16]], gym[17], [gym[18]], cardio[12])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia280':

        sg.popup('WOD 280', [peso[17]], [gym[19]])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia281':

        sg.popup('WOD 281', [peso[18]], [gym[20]], cardio[0])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia282':

        sg.popup('WOD 282', [peso[19]], gym[21], [gym[22]], cardio[1])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia283':

        sg.popup('WOD 283', [peso[20]], [gym[23]])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia284':

        sg.popup('WOD 284', [peso[21]], [gym[24]], cardio[2])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia285':

        sg.popup('WOD 285', [peso[22]], gym[0], [gym[1]], cardio[3])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia286':

        sg.popup('WOD 286', [peso[23]], [gym[1]])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia287':

        sg.popup('WOD 287', [peso[24]], [gym[2]], cardio[4])

    # ATÉ O BOTÃO 288
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia288':

        sg.popup('WOD 288', [peso[25]], gym[3], [gym[4]], cardio[5])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia289':

        sg.popup('WOD 289', [peso[26]], [gym[5]])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia290':

        sg.popup('WOD 290', [peso[27]], [gym[6]], cardio[6])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia291':

        sg.popup('WOD 291', [peso[28]], gym[7], [gym[8]], cardio[7])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia292':

        sg.popup('WOD 292', [peso[29]], [gym[9]])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia293':

        sg.popup('WOD 293', [peso[30]], [gym[10]], cardio[8])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia294':

        sg.popup('WOD 294', [peso[31]], gym[11], [gym[12]], cardio[9])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia295':

        sg.popup('WOD 295', [peso[32]], [gym[13]])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia296':

        sg.popup('WOD 296', [peso[33]], [gym[14]], cardio[10])

    # ATÉ O BOTÃO 300
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia297':

        sg.popup('WOD 297', [peso[34]], gym[15], [gym[16]], cardio[11])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia298':

        sg.popup('WOD 298', [peso[35]], [gym[17]])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia299':

        sg.popup('WOD 299', [peso[36]], [gym[18]], cardio[12])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia300':

        sg.popup('WOD 300', [peso[0]], gym[19], [gym[20]], cardio[0])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia301':

        sg.popup('WOD 301', [peso[1]], [gym[21]])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia302':

        sg.popup('WOD 302', [peso[2]], [gym[22]], cardio[1])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia303':

        sg.popup('WOD 303', [peso[3]], gym[23], [gym[24]], cardio[2])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia304':

        sg.popup('WOD 304', [peso[4]], [gym[0]])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia305':

        sg.popup('WOD 305', [peso[5]], [gym[1]], cardio[3])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia306':

        sg.popup('WOD 306', [peso[6]], gym[1], [gym[2]], cardio[4])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia307':

        sg.popup('WOD 307', [peso[7]], [gym[3]])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia308':

        sg.popup('WOD 308', [peso[8]], [gym[4]], cardio[5])

    # ATÉ O BOTÃO 312
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia309':

        sg.popup('WOD 309', [peso[9]], gym[5], [gym[6]], cardio[6])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia310':

        sg.popup('WOD 310', [peso[10]], [gym[7]])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia311':

        sg.popup('WOD 311', [peso[11]], [gym[8]], cardio[7])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia312':

        sg.popup('WOD 312', [peso[12]], gym[9], [gym[10]], cardio[8])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia313':

        sg.popup('WOD 313', [peso[13]], [gym[11]])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia314':

        sg.popup('WOD 314', [peso[14]], [gym[12]], cardio[9])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia315':

        sg.popup('WOD 315', [peso[15]], gym[13], [gym[14]], cardio[10])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia316':

        sg.popup('WOD 316', [peso[16]], [gym[15]])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia317':

        sg.popup('WOD 317', [peso[17]], [gym[16]], cardio[11])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia318':

        sg.popup('WOD 318', [peso[18]], gym[17], [gym[18]], cardio[12])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia319':

        sg.popup('WOD 319', [peso[19]], [gym[19]])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia320':

        sg.popup('WOD 320', [peso[20]], [gym[20]], cardio[0])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia321':

        sg.popup('WOD 321', [peso[21]], gym[21], [gym[22]], cardio[1])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia322':

        sg.popup('WOD 322', [peso[22]], [gym[23]])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia323':

        sg.popup('WOD 323', [peso[23]], [gym[24]], cardio[2])

    # ATÉ O BOTÃO 324
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia324':

        sg.popup('WOD 324', [peso[24]], gym[0], [gym[1]], cardio[3])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia325':

        sg.popup('WOD 325', [peso[25]], [gym[2]])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia326':

        sg.popup('WOD 326', [peso[26]], [gym[3]], cardio[4])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia327':

        sg.popup('WOD 327', [peso[27]], gym[4], [gym[5]], cardio[5])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia328':

        sg.popup('WOD 328', [peso[28]], [gym[6]])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia329':

        sg.popup('WOD 329', [peso[29]], [gym[7]], cardio[6])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia330':

        sg.popup('WOD 330', [peso[30]], gym[8], [gym[9]], cardio[7])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia331':

        sg.popup('WOD 331', [peso[31]], [gym[10]])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia332':

        sg.popup('WOD 332', [peso[32]], [gym[11]], cardio[8])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia333':

        sg.popup('WOD 333', [peso[33]], gym[12], [gym[13]], cardio[9])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia334':

        sg.popup('WOD 334', [peso[34]], [gym[14]])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia335':

        sg.popup('WOD 335', [peso[35]], [gym[15]], cardio[10])

    # ATÉ O BOTÃO 336
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia336':

        sg.popup('WOD 336', [peso[36]], gym[16], [gym[17]], cardio[11])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia337':

        sg.popup('WOD 337', [peso[0]], [gym[18]])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia338':

        sg.popup('WOD 338', [peso[1]], [gym[19]], cardio[12])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia339':

        sg.popup('WOD 339', [peso[2]], gym[20], [gym[21]], cardio[0])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia340':

        sg.popup('WOD 340', [peso[3]], [gym[22]])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia341':

        sg.popup('WOD 341', [peso[4]], [gym[23]], cardio[1])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia342':

        sg.popup('WOD 342', [peso[5]], gym[24], [gym[0]], cardio[2])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia343':

        sg.popup('WOD 343', [peso[6]], [gym[1]])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia344':

        sg.popup('WOD 344', [peso[7]], [gym[2]], cardio[3])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia345':

        sg.popup('WOD 345', [peso[8]], gym[3], [gym[4]], cardio[4])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia346':

        sg.popup('WOD 346', [peso[9]], [gym[5]])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia347':

        sg.popup('WOD 347', [peso[10]], [gym[6]], cardio[5])

    # ATÉ O BOTÃO 348
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia348':

        sg.popup('WOD 348', [peso[11]], gym[7], [gym[8]], cardio[6])

    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia349':

        sg.popup('WOD 349', [peso[12]], [gym[9]])

    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia350':

        sg.popup('WOD 350', [peso[13]], [gym[10]], cardio[7])

    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia351':

        sg.popup('WOD 351', [peso[14]], gym[11], [gym[12]], cardio[8])

    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia352':

        sg.popup('WOD 352', [peso[15]], [gym[13]])

    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia353':

        sg.popup('WOD 353', [peso[16]], [gym[14]], cardio[9])

    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia354':

        sg.popup('WOD 354', [peso[17]], gym[15], [gym[16]], cardio[10])

    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia355':

        sg.popup('WOD 355', [peso[18]], [gym[17]])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia356':

        sg.popup('WOD 356', [peso[19]], [gym[18]], cardio[11])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia357':

        sg.popup('WOD 357', [peso[20]], gym[19], [gym[20]], cardio[12])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia358':

        sg.popup('WOD 358', [peso[21]], [gym[21]])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia359':

        sg.popup('WOD 359', [peso[22]], [gym[22]], cardio[0])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia360':

        sg.popup('WOD 360', [peso[23]], gym[23], [gym[24]], cardio[1])
    # ATÉ O BOTÃO 372
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia361':

        sg.popup('WOD 361', [peso[24]], [gym[0]])
    # ATÉ O BOTÃO 372
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia362':

        sg.popup('WOD 362', [peso[25]], [gym[1]], cardio[2])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia363':

        sg.popup('WOD 363', [peso[26]], gym[2], [gym[3]], cardio[3])
    # ATÉ O BOTÃO 372
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia364':

        sg.popup('WOD 364', [peso[27]], [gym[4]])
    # ATÉ O BOTÃO 372
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia365':

        sg.popup('WOD 365', [peso[28]], [gym[5]], cardio[4])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia366':

        sg.popup('WOD 366', [peso[29]], gym[6], [gym[7]], cardio[5])
    # ATÉ O BOTÃO 372
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia367':

        sg.popup('WOD 367', [peso[30]], [gym[8]])
    # ATÉ O BOTÃO 372
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia368':

        sg.popup('WOD 368', [peso[31]], [gym[9]], cardio[6])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia369':

        sg.popup('WOD 369', [peso[32]], gym[10], [gym[11]], cardio[7])
    # ATÉ O BOTÃO 372
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia370':

        sg.popup('WOD 370', [peso[33]], [gym[12]])
    # ATÉ O BOTÃO 372
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia371':

        sg.popup('WOD 371', [peso[34]], [gym[13]], cardio[8])
    # ATÉ O BOTÃO 360
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia372':

        sg.popup('WOD 372', [peso[35]], gym[14], [gym[15]], cardio[9])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia373':

        sg.popup('WOD 373', [peso[36]], [gym[16]])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia374':

        sg.popup('WOD 374', [peso[0]], [gym[17]], cardio[10])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia375':

        sg.popup('WOD 375', [peso[1]], gym[18], [gym[19]], cardio[11])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia376':

        sg.popup('WOD 376', [peso[2]], [gym[20]])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia377':

        sg.popup('WOD 377', [peso[3]], [gym[21]], cardio[12])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia378':

        sg.popup('WOD 378', [peso[4]], gym[22], [gym[23]], cardio[0])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia379':

        sg.popup('WOD 379', [peso[5]], [gym[24]])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia380':

        sg.popup('WOD 380', [peso[6]], [gym[0]], cardio[1])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia381':

        sg.popup('WOD 381', [peso[7]], gym[1], [gym[2]], cardio[2])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela2 and event == 'dia382':

        sg.popup('WOD 382', [peso[8]], [gym[3]])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela2 and event == 'dia383':

        sg.popup('WOD 383', [peso[9]], [gym[4]], cardio[3])
    # ATÉ O BOTÃO 384
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela2 and event == 'dia384':

        sg.popup('WOD 384', [peso[10]], gym[5], [gym[6]], cardio[4])

    if window == janela2 and event == 'proximo':

        janela3 = tela3()
        janela2.hide()

    if window == janela3 and event == 'voltar':
        janela3.hide()
        janela2.un_hide()
    
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia385':

        sg.popup('WOD 385', [peso[11]], [gym[7]])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia386':

        sg.popup('WOD 386', peso[12], gym[8], cardio[5])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia387':

        sg.popup('WOD 387', peso[13], gym[9], gym[10], cardio[6])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia388':

        sg.popup('WOD 388', [peso[14]], [gym[11]])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia389':

        sg.popup('WOD 389', peso[15], gym[12], cardio[7])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia390':

        sg.popup('WOD 390', peso[16], gym[13], gym[14], cardio[8])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia391':

        sg.popup('WOD 391', peso[17], gym[15])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia392':

        sg.popup('WOD 392', peso[18], gym[16], cardio[9])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia393':

        sg.popup('WOD 393', peso[19], gym[17], gym[18], cardio[10])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia394':

        sg.popup('WOD 394', peso[20], gym[19])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia395':

        sg.popup('WOD 395', peso[21], gym[20], cardio[11])
    # ATÉ O BOTÃO 396
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia396':

        sg.popup('WOD 396', peso[22], gym[21], gym[22], cardio[12])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia397':

        sg.popup('WOD 397', peso[23], gym[23])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia398':

        sg.popup('WOD 398', peso[24], gym[24], cardio[0])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia399':

        sg.popup('WOD 399', peso[25], gym[0], gym[1], cardio[1])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia400':

        sg.popup('WOD 400', peso[26], gym[2])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia401':

        sg.popup('WOD 401', peso[27], gym[3], cardio[2])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia402':

        sg.popup('WOD 402', peso[28], gym[4], gym[5], cardio[3])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia403':

        sg.popup('WOD 403', peso[29], gym[6])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia404':

        sg.popup('WOD 404', peso[30], gym[7], cardio[4])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia405':

        sg.popup('WOD 405', peso[31], gym[8], gym[9], cardio[5])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia406':

        sg.popup('WOD 406', peso[32], gym[10])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia407':

        sg.popup('WOD 407', peso[33], gym[11], cardio[6])
    # ATÉ O BOTÃO 408
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia408':

        sg.popup('WOD 408', peso[34], gym[12], gym[13], cardio[7])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia409':

        sg.popup('WOD 409', peso[35], gym[14])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia410':

        sg.popup('WOD 410', peso[36], gym[15], cardio[8])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia411':

        sg.popup('WOD 411', peso[0], gym[16], gym[17], cardio[9])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia412':

        sg.popup('WOD 412', peso[1], gym[18])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia413':

        sg.popup('WOD 413', peso[2], gym[19], cardio[10])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia414':

        sg.popup('WOD 414', peso[3], gym[20], gym[21], cardio[11])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia415':

        sg.popup('WOD 415', peso[4], gym[22])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia416':

        sg.popup('WOD 416', peso[5], gym[23], cardio[12])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia417':

        sg.popup('WOD 417', peso[6], gym[24], gym[0], cardio[0])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia418':

        sg.popup('WOD 418', peso[7], gym[1])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia419':

        sg.popup('WOD 419', peso[8], gym[2], cardio[1])
    # ATÉ O BOTÃO 420
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia420':

        sg.popup('WOD 420', peso[9], gym[3], gym[4], cardio[2])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia421':

        sg.popup('WOD 421', peso[10], gym[5])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia422':

        sg.popup('WOD 422', peso[11], gym[6], cardio[3])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia423':

        sg.popup('WOD 423', peso[12], gym[7], gym[8], cardio[4])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia424':

        sg.popup('WOD 424', peso[13], gym[9])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia425':

        sg.popup('WOD 425', peso[14], gym[10], cardio[5])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia426':

        sg.popup('WOD 426', peso[15], gym[11], gym[12], cardio[6])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia427':

        sg.popup('WOD 427', peso[16], gym[13])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia428':

        sg.popup('WOD 428', peso[17], gym[14], cardio[7])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia429':

        sg.popup('WOD 429', peso[18], gym[15], gym[16], cardio[8])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia430':

        sg.popup('WOD 430', peso[19], gym[17])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia431':

        sg.popup('WOD 431', peso[20], gym[18], cardio[9])
    # ATÉ O BOTÃO 432
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia432':

        sg.popup('WOD 432', peso[21], gym[19], gym[20], cardio[10])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia433':

        sg.popup('WOD 433', peso[22], gym[21])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia434':

        sg.popup('WOD 434', peso[23], gym[22], cardio[11])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia435':

        sg.popup('WOD 435', peso[24], gym[23], gym[24], cardio[12])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia436':

        sg.popup('WOD 436', peso[25], gym[0])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia437':

        sg.popup('WOD 437', peso[26], gym[1], cardio[0])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia438':

        sg.popup('WOD 438', peso[27], gym[2], gym[3], cardio[1])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia439':

        sg.popup('WOD 439', peso[28], gym[4])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia440':

        sg.popup('WOD 440', peso[29], gym[5], cardio[2])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia441':

        sg.popup('WOD 441', peso[30], gym[6], gym[7], cardio[3])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia442':

        sg.popup('WOD 442', peso[31], gym[8])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia443':

        sg.popup('WOD 443', peso[32], gym[9], cardio[4])
    # ATÉ O BOTÃO 444
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia444':

        sg.popup('WOD 444', peso[33], gym[10], gym[11], cardio[5])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia445':

        sg.popup('WOD 445', peso[34], gym[12])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia446':

        sg.popup('WOD 446', peso[35], gym[13], cardio[6])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia447':

        sg.popup('WOD 447', peso[36], gym[14], gym[15], cardio[7])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia448':

        sg.popup('WOD 448', peso[0], gym[16])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia449':

        sg.popup('WOD 449', peso[1], gym[17], cardio[8])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia450':

        sg.popup('WOD 450', peso[2], gym[18], gym[19], cardio[9])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia451':

        sg.popup('WOD 451', peso[3], gym[20])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia452':

        sg.popup('WOD 452', peso[4], gym[21], cardio[10])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia453':

        sg.popup('WOD 453', peso[5], gym[22], gym[23], cardio[11])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia454':

        sg.popup('WOD 454', peso[6], gym[24])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia455':

        sg.popup('WOD 455', peso[7], gym[0], cardio[12])
    # ATÉ O BOTÃO 456
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia456':

        sg.popup('WOD 456', peso[8], gym[1], gym[2], cardio[0])
    # ATÉ O BOTÃO 468
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 2 ELEMENTOS
    if window == janela3 and event == 'dia457':

        sg.popup('WOD 457', peso[9], gym[3])
    # ATÉ O BOTÃO 468
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 3 ELEMENTOS
    if window == janela3 and event == 'dia458':

        sg.popup('WOD 458', peso[10], gym[4], cardio[1])
    # ATÉ O BOTÃO 468
    # PESO = 36 ELEMENTOS, GYM = 24 ELEMENTOS, CARDIO = 12 ELEMENTOS
    # 4 ELEMENTOS
    if window == janela3 and event == 'dia459':

        sg.popup('WOD 459', peso[11], gym[5], gym[6], cardio[2])
         

    
    
    