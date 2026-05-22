import requests
from bs4 import BeautifulSoup
import pandas as pd

Names=[]
prices=[]
desc=[]
reviews=[]

url="https://www.airbnb.com/s/Delhi--India/homes?adults=1&refinement_paths%5B%5D=%2Fhomes&place_id=ChIJL_P_CXMEDTkRw0ZdG-0GVvw&location=Delhi%2C+India"

r=requests.get(url)
soup=BeautifulSoup(r.text,"lxml")
box = soup.find_all("div",class_="fgdo31e atm_lh_1fjmi68 atm_vy_chrnpt atm_j3_10maqu6 dir dir-ltr")

#print(r)


np = box.find("a",class_="l1ovpqvx atm_npmupv_14b5rvc_10saat9 atm_4s4swg_18xq13z_10saat9 atm_u9em2p_1r3889l_10saat9 atm_1ezpcqw_1u41vd9_10saat9 atm_fyjbsv_c4n71i_10saat9 atm_1rna0z7_1uk391_10saat9 c108dnpb atm_mk_h2mmj6 atm_9s_1txwivl atm_h_1h6ojuz atm_fc_1h6ojuz atm_bb_idpfg4 atm_26_1j28jx2 atm_3f_glywfm atm_7l_b0j8a8 atm_gi_idpfg4 atm_l8_idpfg4 atm_uc_oxy5qq atm_kd_glywfm atm_gz_exct8b atm_uc_glywfm__1rrf6b5 atm_26_ppd4by_1rqz0hn_uv4tnr atm_tr_kv3y6q_csw3t1 atm_26_ppd4by_1ul2smo atm_3f_glywfm_jo46a5 atm_l8_idpfg4_jo46a5 atm_gi_idpfg4_jo46a5 atm_3f_glywfm_1icshfk atm_kd_glywfm_19774hq atm_70_glywfm_1w3cfyq atm_uc_1wx0j5_9xuho3 atm_70_1j5h5ka_9xuho3 atm_26_ppd4by_9xuho3 atm_uc_glywfm_9xuho3_1rrf6b5 atm_7l_156bl0x_1o5j5ji atm_9j_13gfvf7_1o5j5ji atm_26_1j28jx2_154oz7f atm_92_1yyfdc7_vmtskl atm_9s_1ulexfb_vmtskl atm_mk_stnw88_vmtskl atm_tk_1ssbidh_vmtskl atm_fq_1ssbidh_vmtskl atm_tr_pryxvc_vmtskl atm_vy_1vi7ecw_vmtskl atm_e2_1vi7ecw_vmtskl atm_5j_1ssbidh_vmtskl atm_mk_h2mmj6_1ko0jae dir dir-ltr").get("href")
cnp = "https://www.airbnb.com"+np
#print(cnp)

url = cnp
r=requests.get(url)
soup=BeautifulSoup(r.text,"lxml")


name1 = box.find_all("div",class_="t1jojoys atm_g3_1kw7nm4 atm_ks_15vqwwr atm_sq_1l2sidv atm_ld_l4hv9n atm_gp_7iojc0 atm_9s_cj1kg8 atm_6w_1e54zos atm_fy_1vgr820 atm_7l_hfv0h6 atm_cs_1mexzig atm_w4_1eetg7c atm_ks_zryt35__1rgatj2 dir dir-ltr")
#print(name1)
for i in name1:
    name = i.text
    Names.append(name)
print(len(Names))

price1 = box.find_all("span",class_="u174bpcy atm_7l_mhi6a6 atm_cs_80qqwn atm_rd_14k51in atm_rq_glywfm atm_cs_l3jtxx__1v156lz dir dir-ltr")
for i in price1:
    price=i.text
    prices.append(price)
print(len(prices))

desc1 = box.find_all("div",class_="s1cjsi4j atm_g3_1kw7nm4 atm_ks_15vqwwr atm_sq_1l2sidv atm_9s_cj1kg8 atm_6w_1e54zos atm_fy_1vlb1yz atm_7l_xeyu1p atm_ks_zryt35__1rgatj2 f1v0rf5q atm_da_cbdd7d dir dir-ltr")
for i in desc1:
    d=i.text
    desc.append(d)
print(len(desc))

review1 = box.find_all("span",class_="a8jt5op atm_3f_idpfg4 atm_7h_hxbz6r atm_7i_ysn8ba atm_e2_t94yts atm_ks_zryt35 atm_l8_idpfg4 atm_vv_1q9ccgz atm_vy_t94yts au0q88m atm_mk_stnw88 atm_tk_idpfg4 dir dir-ltr")
for i in review1:
    review=i.text
    reviews.append(review)
print(len(reviews))

# df = pd.DataFrame({"Name":Names,"Price":prices,"Stay Description":desc,"Reviews":reviews})
# print(df)
# #df.to_csv("moblie_produts1.csv")