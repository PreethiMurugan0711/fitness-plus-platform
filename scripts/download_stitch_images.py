import os
import urllib.request

IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "static", "images")
os.makedirs(IMAGES_DIR, exist_ok=True)

stitch_images = {
    "hero_workout.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuDdfN_uwcwJO96pJWlkXoawf3t03p3cE7LIx5svNAda2echMn7-ukrB4LLl906Ko1ybMcminhF3F4R7m8YnFS8uNkjFAQQoFFzvXFxZG7uLIK5d4h_Wyjq-jE6qfS7d_VV2LYkM9GbUOOrue3aomOa1vpmZ0H5TdY0MSBA0ByGQ7eRrbzu9LV1I5oJSILoHMEcfltE7hc5CFX3riNdW6w_PAgfT8taHKP8l6dBzNrip7VerEspyETfx5g",
    "bench_press.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuBxiaySMkITJCeZ4_usDCtgoMhwpjHOjdmpBD7y2oBhF5DrADRXCCTruEWHZRu2wkdmB72QbX9H3rshkc1zNOcQBm-N9aHqRlo6E2z6Ks-rVETeoTJc8_C7UebCdoi39yhTzT_IhtXMUt12hkNJNso3zSMMaVlkD_eadQd5-QjESkopY-MMLydvG-mZM7bcPQOd6eGk3l06ssTkrQ5FkGie6gddvyzD4oLJP8N-1USrSLRZhzOsSCfIqg",
    "dumbbell_row.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuCJR1y-F0FHlOqIhKro99k5Sf23sI79zJh_HLPwfawB0e7tBvG0zO2OogNIsShtiGSH4rwmOeXTBBAIlZdSeFmnUlHKIpD9aUL5KcTmDLHwzeck948RA06EuJV6I-Tdz9A-O3otxSi70Bc6qI6D7rWm8p7ezuVdnqqnKIcBWmxVho6NddAHPzodTJuDXWRYgHOeuGBAx8PfAAh-qR_gFRFW7wYvTJz1W1Ev1r1sq430jp4Io6xQ_SlsTQ",
    "shoulder_press.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuC0QxyUYe0pgRnLCGuJf_yFeT1I5rfaPhbkc6XR-Ic1XxiVutwiDx4D5dw_gu9Kpe40466MvmO7VT0iTkCOlocjngGtlcZB9ZYL1HXJDjptdEfenNE8LZjsroCaQVqTklV8lhl6MfmF1qs03BsSPQwhabhR118waxr5eOsI7xw8k_tRObmDMTSTXCtrtCno1PaUWyr68oVhMxCvikp6l0bCXfgDp14bWD4RFL-GILP7DfamvsGDDU6Tg",
    "workout_session_bench.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuDSVUPYEA6dV9bOT4kvs3AF2izL_in_hT3NSK5Zn53iAMfZZIq8DRe3vGtkPjageZZNRfHF0honSFuGJ_C_IAktwPxrDRaFPMqVypWomfgPIUM4aFfeCVaORRWBuCrYtJFfxB_nNHeOND7IgiqElv1epHR5hTX6GH-C-NbRyK_i7om_n41W0mxsOXsw2tJP51F0UUDjema_XUZPVXUg_2LqLzOaUDmoajvtegKi-tWtVj2IERrD9plIGg",
    "workout_mobile_chest.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuDyeutV1DqTB1jUbMNp7TZE2YsantF_zXNFSw_ROVSIuINXHWLi4gQi7MxcyCCNizbpmdF20t8JZ4-p2Hg0Kn9I24m6-HH4jqCvRnkGZKuzRxk7RdVcIVF5rHES9CCsTsADrA9B1D5TUqiV0B-SpnIz0XaqD01Kr5NRlxtL4NqTguRF6gU0iem4RDl3PpvKtCVhAhI0abQk4h-Vadb4WMECqfNHOBD90SJrOnInbx_pnd7Cvw_YS6ZXEg",
    "kettlebell_swing.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuA25f1cETJzde8C1UITu-FQoK6nHYiUuhVehA57j1G-e4BSNLdGJgkSyS_f6E7Y6ffPJVaYx4-3fSXCCw2O7zSPS75WmTov8J_BKDoxo7wKqkFajq-_mWU4fsTEavDJx851e7LHBN9VpJ8D0v4u5J8pUEyL1nuKuanBNFjkqUwvDg9bY7rhP32ZPSSJ9jPXxotyH-BLwjlxZpLTX_qHLnCnxuM9NjHmcVeLI65m70d7v_PGR2CRQnddEQ",
    "deadlift.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuCa4ZJQOph1pJAhD6DMfzHCiNJWXJsggfqVpFng9eUcw5InSj8zCN_DhiWW0DKmYxMTu63UucixVS97_5YTYuKo0eCg1xowJzMZwCqGz1viAFGTNmkApuqndtFDFDFZigeQCwUBOgQ-j9etRefFdInK5_xl-8lHvDNpYLg8kARp5ydav3q81mlTPd7aE-7kWix4RNf25Sy9iTdIky-nmhjtBIsBeAL5gmN-Gdl38FWa6-4W-KBhzQufiw",
    "profile_user.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuAXLrD7xZxDjq_XbzE0hKcZloV3WY_LD_qgcnequbFcf2rxTkzhyB70f03M_hsOb3ayRHjZv-yxwpyhFSBEOpq2hPvBE43iI0hCUe_5hSh1Fr4EqPCVuQzMhOkXF6kqcRyFv3Rhwlcq5yhZ0okltP13z48h8L2GM4UXavLodX2f4h0vz3QReP4OAk54u1bp2M0r2mo-naNiaCH8DPTjMaoiVu605AMo2Vpj2Ma-1IH7T1XPtxq_2jQ_qg",
    "avatar_male.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuCOwgnj-JKobvZxix0s8dR2KIX88VqSzsAH6pCXupM7DNoHcmlms4xJASx57XhSeBmPRM9lCXZEc1KHMpOxvnwCOUUzyHwuUjMaagY-z7NQoMmwx8XO_SUCSOkpUHaDofDeBj3UexTo9tefYHLEyE-Te2ZVVbVoLWciUfPAK0k9yfI9_X0NsBVuOpmOLoz82coTSZbgsmBf7E3AxdECKmXZBQuf87Twvc-J6Ll2fClyNUvACiCosjEPvQ",
    "avatar_female.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuBXFCkWRX8JPxQTPiunrl3OW2cLN46PR6LB-yfWbejSXWRj2mXjjMx6vMpOGEjw9TriZ-le1jnH01pG91_VL_h05p8-lp9xGXK-vEsUoir90oRV4Zc6LWg-VGlkKh7a2Ve8b2DQzYqDqSdwKMVg1MwWdacB-QH-sVNuWvZd0v-l3F43tVug3uH3q4LmYlAMubw9Ed8bJVBg7EGdBkdCE3m_eyhObvOJ0tscRo1p6aJdxYIea1rmBkr3Qg",
    "focus_strength.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuCTn3HJRp3Oi-oBaSGvrT-vXUINLbyrFV_xMRlCrjDc4jOnGrkGV_KWkXlvkijET76qYrMeytTmd3QiCA_3667_KDm-SsCXxX_kblo5GAZ2IiUogFe5Y0oVyPDOmQTpKyJauCZCs_Xpm45hZBzOh_9YmR7OWBRqsEGAA1msfzGsu4bMIAFvxGJ6f2yC6-JEY8mt9f5Do3TGWDg-rmfu1m-kyfgmgmZYbsmApjphiWBYTlVa9G0FcX2_Ng",
    "focus_cardio.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuBxDrmLDsxk5B-Qx9Z8nL4cRGkVWXTjCDEHLIQwzc8b74K6i06mzeKIqhyjunKQcpSpKOLc9r83nxBN6RZskZ2-PbGohg6lyk1zj4Tp1CjzWqR-Gmdeem7tagq9pOEJjR5ro5nP0cOnzvaPWa4rv2SPbhK43zAGpV0bWDBgL-CvsgGQ77m4SD4DayoSHS_4GDwyGv-Ag27YctYgb6CA6fTMgd_SVDK4pc1KpiBVGICThYukQdAG_eFEVA",
    "focus_flexibility.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuB669JmFRRtXeR4AOHRRSP8n7QkbwYHoVtxy2vzRsJ5VCodyX1DyA_pfp0jIcg6Bjji8Buc2mwOwprX9JE4rzGEe5bLsRP_-AMiqw-HhVUfyuRoTeXssZu8RR2QXHbwA5QyvXGzTzDBL8FWWxk4PIaOy7wT7nlqsxL4ONxXZHQU4958UpPaV84Lhi7Zl97AzmIlIL0zknUaYQhylsYTwIj62rm8WjF34z5TuToWJq9cYLKYQAuLWhj2Pg",
    "breakfast_bowl.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuBF4PAT86-s5_QBiDwxwqVn6Me_I0JmKgEtPoHDEX_5iYkVZUW3bYShbc7atR1MCjbif7zb0MnN1ixgZ3jTZ9EmKfbQg9GqVBsMLPUjcxy9mUsJJMRSRhloUs8WSG4Pbx3tvZOA7WVyFcqGr_9C7AJCoyxsp_Y-R9JqqpTe1Uj3VR52WYAFFn5xpMRurJhHJWQFB93ZT-5Od5qPlX75ZNUUPy12TVM04Blv9Ea-LB7xPTqUufxxy1J1_w",
    "lunch_bowl.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuDSiNm5ApIzxCyjcvfd5I90En0-GDRik57hMbJ8mXArh5VyplxN3KadcyGCi5EYy2PlZ1bRa46P81QVkxbplpNcqnnSgdzXIstvX276JcrinkJeHoQbLDScX9o9i_xoMvEaPmLJyIF1xQWfMMUjgan_ArKwsHudJfXlIwVFqlJtS-FVUCJtmo567QeBKo-lkNpv-P5_0QsWLw572HWdSuG3O_6jpYhMHi-IVoni3xUyK6YvaRPZ33fDuA",
    "snack_bowl.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuBnP8WVOSdbFx-jUeCqcV5PypuFSLjksOKHlm_mQychAw3v456o_XoY2UiZkT8Q4hhuPXswJL7yYtRHpjqsgCyvs3CC6nEzEAm9Gyb2nz-72tVbJ-HcT7EUVjlG1f7whWGgWZpIcnk4eJpydhWBRRPo-68uCO3z9I-17mXrUCWGDLCZu5CFRAN5Nw29167qJi-AUgpX164cZXYrI3Wmg2wTwEu4Y1ALemvHLnv90WbSPRYX20C6DMHoMQ",
    "dinner_bowl.jpg": "https://lh3.googleusercontent.com/aida-public/AB6AXuDVj-b-HvOM4SlZMnEBGdb7dya4mDXaVLuK53ickXy_io1jhTcXW-RPNPODqNJIl4BmCOLzPB_FdsplWYsWA3mBe1fIVOYUNxEr4Jbx6pH8GyBrgbjmEYeCLbhl_uQXRGvv9MnuoWn72lwPSA5rMyNPyCQEGnKa-ZZ8wpgoon12z-juPsIW7asYwKa5W585TqJpTFyi32ePwAFX4tcifQxCk758iyWrAtP-rXGS9LulT3NswqaaQwn09Q"
}

headers = {'User-Agent': 'Mozilla/5.0'}
for filename, url in stitch_images.items():
    file_path = os.path.join(IMAGES_DIR, filename)
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as response, open(file_path, 'wb') as out_file:
            out_file.write(response.read())
        print(f"Downloaded {filename}")
    except Exception as e:
        print(f"Failed {filename}: {e}")

print("Stitch image download complete.")
