import random

import streamlit as st


BUDGET = 10_000
CHARACTERS = ["남자 어린이", "여자 어린이"]
AVATAR_ART = {
    "남자 어린이": """
        <svg viewBox="0 0 120 120" role="img" aria-label="남자 어린이 그림">
          <circle cx="60" cy="60" r="58" fill="#dff2ff"/>
          <path d="M23 112c3-24 17-36 37-36s34 12 37 36" fill="#4387d8"/>
          <path d="M49 73h22v17H49z" fill="#f3b88f"/>
          <ellipse cx="60" cy="52" rx="29" ry="34" fill="#ffd2ad"/>
          <path d="M31 49c-2-26 12-39 31-39 19 0 31 12 29 36-8-4-14-12-17-20-10 10-24 15-43 15z" fill="#49352f"/>
          <circle cx="49" cy="54" r="2.5" fill="#49352f"/>
          <circle cx="71" cy="54" r="2.5" fill="#49352f"/>
          <path d="M53 67q7 6 14 0" fill="none" stroke="#b75d58" stroke-width="3" stroke-linecap="round"/>
        </svg>
    """,
    "여자 어린이": """
        <svg viewBox="0 0 120 120" role="img" aria-label="여자 어린이 그림">
          <circle cx="60" cy="60" r="58" fill="#ffe5f1"/>
          <path d="M23 112c3-24 17-36 37-36s34 12 37 36" fill="#d969a4"/>
          <path d="M49 73h22v17H49z" fill="#f3b88f"/>
          <path d="M31 57c-6-27 4-47 29-47 25 0 36 20 29 48l-4 23-11-8H45l-11 9z" fill="#5b3a36"/>
          <ellipse cx="60" cy="52" rx="27" ry="33" fill="#ffd2ad"/>
          <path d="M34 47c2-25 13-36 29-36 15 0 26 10 28 31-10-2-18-10-22-19-8 12-20 19-35 24z" fill="#5b3a36"/>
          <path d="M82 20l5-11 7 11 11 2-8 8 2 11-12-6-10 6 2-11-8-8z" fill="#ffc94e"/>
          <circle cx="50" cy="54" r="2.5" fill="#49352f"/>
          <circle cx="70" cy="54" r="2.5" fill="#49352f"/>
          <path d="M53 67q7 6 14 0" fill="none" stroke="#b75d58" stroke-width="3" stroke-linecap="round"/>
        </svg>
    """,
}
PRODUCTS = [
    {"id": "banana", "name": "바나나", "emoji": "🍌", "price": 1_000, "tags": ["식품", "과일"]},
    {"id": "apple", "name": "사과", "emoji": "🍎", "price": 1_500, "tags": ["식품", "과일"]},
    {"id": "milk", "name": "우유", "emoji": "🥛", "price": 2_000, "tags": ["식품", "음료"]},
    {"id": "bread", "name": "식빵", "emoji": "🍞", "price": 1_800, "tags": ["식품", "간식"]},
    {"id": "juice", "name": "주스", "emoji": "🧃", "price": 1_200, "tags": ["식품", "음료"]},
    {"id": "snack", "name": "과자", "emoji": "🍪", "price": 900, "tags": ["식품", "간식"]},
    {"id": "pencil", "name": "연필", "emoji": "✏️", "price": 700, "tags": ["학용품"]},
    {"id": "notebook", "name": "공책", "emoji": "📒", "price": 1_300, "tags": ["학용품"]},
    {"id": "eraser", "name": "지우개", "emoji": "🧽", "price": 500, "tags": ["학용품"]},
    {"id": "crayons", "name": "색연필", "emoji": "🖍️", "price": 2_500, "tags": ["학용품"]},
]
MISSIONS = [
    {
        "title": "소풍 도시락을 구출하라!",
        "story": "🚨 삐용삐용! 소풍 출발 5분 전인데 도시락이 텅 비었다! 식품 코너로 달려가 친구들 간식을 구해!",
        "goal": "식품만 골라 4,000원 이상, 7,000원 안에 맞춰라!",
        "budget": 7_000,
        "allowed_tags": ["식품"],
        "min_spend": 4_000,
    },
    {
        "title": "과일 코너 비상사태!",
        "story": "⚠️ 비타민 경보 발령! 과일 바구니가 텅 비었다. 과일만 골라 건강 간식을 만들어!",
        "goal": "과일만 2개 이상 담고, 2,500원 이상 맞춰라!",
        "budget": 5_000,
        "allowed_tags": ["과일"],
        "min_items": 2,
        "min_spend": 2_500,
    },
    {
        "title": "엄마가 용돈을 줄이셨다!",
        "story": "🚨 엄마가 오늘 용돈을 10,000원에서 6,000원으로 줄이셨어! 아침 식품을 챙기고 잔돈도 지켜!",
        "goal": "식품만 3개 이상 담고, 2,000원 이상 남겨라!",
        "budget": 6_000,
        "allowed_tags": ["식품"],
        "min_items": 3,
        "max_spend": 4_000,
    },
    {
        "title": "용돈 삭감 긴급 경보!",
        "story": "📢 엄마의 긴급 공지: 오늘 장보기 용돈은 딱 4,000원! 필요한 물건을 골라 작전을 성공시켜!",
        "goal": "물건을 3개 이상 담고, 4,000원을 넘기지 마라!",
        "budget": 4_000,
        "min_items": 3,
        "max_spend": 4_000,
    },
    {
        "title": "수업 종 치기 전 학용품을 배달하라!",
        "story": "🚨 선생님 무전! 수업 시작까지 얼마 안 남았다. 문구 코너에서 학용품을 긴급 확보해!",
        "goal": "학용품만 3개 이상 담고, 5,000원 안에 맞춰라!",
        "budget": 5_000,
        "allowed_tags": ["학용품"],
        "min_items": 3,
        "max_spend": 5_000,
    },
    {
        "title": "형이 자기 것도 사달랜다!",
        "story": "😱 형이 갑자기 자기 것도 사달래! 형 몫까지 챙겨야 해. 식품과 학용품을 골라 예산을 지켜!",
        "goal": "식품·학용품을 모두 담고, 3개 이상 골라 2,000원 이상 남겨라!",
        "budget": 10_000,
        "required_tags": ["식품", "학용품"],
        "min_items": 3,
        "max_spend": 8_000,
    },
    {
        "title": "엄마의 잔돈 사수 명령!",
        "story": "🔔 엄마가 말했어! 다음 장보기를 위해 꼭 2,000원은 남겨야 해. 물건을 잘 골라 임무를 완수해!",
        "goal": "물건을 4개 이상 담고, 2,000원 이상 남겨라!",
        "budget": 7_000,
        "min_items": 4,
        "max_spend": 5_000,
    },
    {
        "title": "간식 배달 긴급 출동!",
        "story": "🚨 간식 배달 요청이 한꺼번에 들어왔다! 식품을 네 가지 이상 담아 기다리는 손님들을 구해!",
        "goal": "식품만 4개 이상 담고, 5,000원 이상 채워라!",
        "budget": 6_000,
        "allowed_tags": ["식품"],
        "min_items": 4,
        "min_spend": 5_000,
    },
    {
        "title": "형이 준 돈은 딱 6,500원!",
        "story": "📣 형이 돈을 맡기며 말했어. \"6,000원어치만 정확히 사 와!\" 거스름돈까지 계산해 작전을 성공시켜!",
        "goal": "합계를 정확히 6,000원으로 맞춰라!",
        "budget": 6_500,
        "exact_spend": 6_000,
    },
    {
        "title": "최종 경보! 장바구니를 채워라!",
        "story": "🔥 최종 긴급 미션! 갑자기 손님이 몰려왔어. 장바구니를 가득 채우되 예산을 1원도 넘기지 마!",
        "goal": "물건을 8개 이상 담고, 10,000원에 딱 맞춰라!",
        "budget": BUDGET,
        "min_items": 8,
        "exact_spend": BUDGET,
    },
]
SHELF_LABELS = [
    "🍎 과일과 음료 코너",
    "🍞 빵과 간식 코너",
    "✏️ 학용품 코너",
    "🖍️ 색칠 도구 코너",
]


def get_mission_issues(mission, products):
    total = sum(product["price"] for product in products)
    issues = []
    budget = mission.get("budget", BUDGET)

    if total > budget:
        issues.append(f"이번 미션 예산인 {budget:,}원을 넘기지 마세요.")

    allowed_tags = mission.get("allowed_tags")
    if allowed_tags and any(
        not any(tag in product["tags"] for tag in allowed_tags)
        for product in products
    ):
        issues.append(f"{' 또는 '.join(allowed_tags)} 상품만 골라 주세요.")

    for tag in mission.get("required_tags", []):
        if not any(tag in product["tags"] for product in products):
            issues.append(f"{tag} 상품도 하나 이상 담아 주세요.")

    min_items = mission.get("min_items")
    if min_items and len(products) < min_items:
        issues.append(f"물건을 {min_items}개 이상 담아 주세요.")

    exact_spend = mission.get("exact_spend")
    if exact_spend is not None and total != exact_spend:
        issues.append(f"합계를 정확히 {exact_spend:,}원으로 맞춰 주세요.")
    else:
        min_spend = mission.get("min_spend")
        if min_spend is not None and total < min_spend:
            issues.append(f"합계가 {min_spend:,}원 이상이 되도록 골라 주세요.")

        max_spend = mission.get("max_spend")
        if max_spend is not None and total > max_spend:
            issues.append(f"합계를 {max_spend:,}원 이하로 맞춰 주세요.")

    return issues


st.set_page_config(page_title="수학 장보기", page_icon="🛒")
st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 12% 8%, #fff6cf 0, transparent 32%),
            linear-gradient(180deg, #f8fbff 0%, #fffaf0 100%);
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 1120px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }
    .market-sign {
        position: relative;
        overflow: hidden;
        margin: 0 0 1.5rem;
        padding: 1.8rem 2rem;
        border: 4px solid #fff;
        border-radius: 28px;
        color: #fff;
        background: linear-gradient(120deg, #ff765e, #f54b67 55%, #bb4b94);
        box-shadow: 0 12px 0 #e7b5a6, 0 18px 30px #c85d4730;
        text-align: center;
    }
    .market-sign:before {
        position: absolute;
        inset: 0 0 auto;
        height: 12px;
        background: repeating-linear-gradient(
            90deg, #fff 0 28px, #ffe2aa 28px 56px
        );
        content: "";
    }
    .market-sign h1 {
        margin: .25rem 0 .4rem;
        color: white;
        font-size: clamp(2rem, 5vw, 3.2rem);
        letter-spacing: -.04em;
        text-shadow: 0 3px 0 #b83e5b;
    }
    .market-sign p {
        margin: 0;
        color: #fff8e9;
        font-size: 1.05rem;
    }
    .mission-card {
        position: relative;
        overflow: hidden;
        margin: .5rem 0 1.5rem;
        padding: 1.45rem 1.5rem 1.35rem;
        border: 4px solid #fff;
        border-radius: 22px;
        color: #fff;
        background: linear-gradient(120deg, #7d1625, #cf2938 58%, #f05b32);
        box-shadow: 0 7px 0 #e7b6a8, 0 12px 20px #64202a35;
    }
    .mission-card:before {
        position: absolute;
        inset: 0 0 auto;
        height: 10px;
        background: repeating-linear-gradient(
            90deg, #ffd64f 0 24px, #2c2630 24px 48px
        );
        content: "";
    }
    .mission-card .mission-number {
        display: flex;
        align-items: center;
        gap: .55rem;
        margin-top: .2rem;
        color: #fff3bd;
        font-size: .95rem;
        font-weight: 900;
        letter-spacing: .08em;
    }
    .mission-light {
        width: 13px;
        height: 13px;
        border: 2px solid #fff;
        border-radius: 50%;
        background: #ffdf4f;
        box-shadow: 0 0 12px #fff3a7;
        animation: emergency-flash .75s ease-in-out infinite alternate;
    }
    .mission-light.red {
        background: #ff344b;
        box-shadow: 0 0 12px #ff8a86;
        animation-delay: .35s;
    }
    @keyframes emergency-flash {
        from { opacity: 1; transform: scale(1); }
        to { opacity: .35; transform: scale(.78); }
    }
    .mission-card h2 {
        margin: .4rem 0;
        color: white;
        font-size: 1.5rem;
    }
    .mission-card p {
        margin: .35rem 0 .8rem;
        color: #f3f5ff;
    }
    .mission-card .mission-goal {
        display: block;
        padding: .65rem .85rem;
        border-radius: 12px;
        color: #423818;
        background: #ffe89c;
        font-weight: 800;
        text-transform: none;
    }
    .avatar-card {
        margin: .4rem 0 .8rem;
        padding: .8rem;
        border: 2px solid #e8edf5;
        border-radius: 20px;
        background: linear-gradient(180deg, #fff, #f8f6ff);
        box-shadow: 0 5px 0 #dce5f2;
        text-align: center;
    }
    .avatar-card svg {
        display: block;
        width: min(100%, 130px);
        margin: 0 auto .35rem;
    }
    .avatar-card strong {
        color: #38435a;
    }
    h2, h3 {
        color: #29364d;
    }
    div[data-testid="stMetric"] {
        padding: 1rem 1.2rem;
        border: 2px solid #f4d276;
        border-radius: 18px;
        background: linear-gradient(135deg, #fff8d9, #fff);
        box-shadow: 0 5px 0 #f1dfab;
    }
    .product-card {
        min-height: 148px;
        margin: .25rem .1rem .75rem;
        padding: 1rem .7rem .8rem;
        border: 2px solid #e8edf5;
        border-radius: 20px;
        background: linear-gradient(180deg, #fff 0%, #f5f8ff 100%);
        box-shadow: 0 5px 0 #dce5f2, 0 9px 16px #324b6810;
        text-align: center;
        transition: transform .18s ease, box-shadow .18s ease;
    }
    .product-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 0 #dce5f2, 0 14px 20px #324b6818;
    }
    .product-card.selected {
        border-color: #54bb8b;
        background: linear-gradient(180deg, #f0fff7, #fff);
        box-shadow: 0 5px 0 #bce7d1;
    }
    .product-emoji {
        font-size: 3.2rem;
        line-height: 1.2;
    }
    .product-name {
        margin-top: .25rem;
        color: #29364d;
        font-size: 1.08rem;
        font-weight: 800;
    }
    .price-tag {
        display: inline-block;
        margin-top: .4rem;
        padding: .18rem .7rem;
        border-radius: 999px;
        color: #8a4b11;
        background: #fff0c2;
        font-weight: 800;
    }
    .shelf-label {
        margin: .3rem 0 .55rem;
        color: #58677c;
        font-size: .9rem;
        font-weight: 800;
    }
    [class*="st-key-shelf_"] {
        margin: .4rem 0 1.2rem;
        padding: .4rem 1rem .1rem;
        border: 2px solid #e7c797;
        border-bottom: 13px solid #a96d3c;
        border-radius: 18px 18px 9px 9px;
        background:
            linear-gradient(180deg, #fff9e9 0%, #f8e9ce 88%, #d29a60 89%);
        box-shadow: 0 7px 0 #794c32, 0 12px 18px #50391a18;
    }
    [class*="st-key-toggle_"] button,
    [data-testid="stFormSubmitButton"] button,
    [data-testid="stButton"] button {
        min-height: 2.7rem;
        border: 0;
        border-radius: 14px;
        color: #fff;
        background: linear-gradient(135deg, #ff8a4c, #f35e67);
        box-shadow: 0 4px 0 #cb4c51;
        font-weight: 800;
        transition: transform .15s ease, filter .15s ease;
    }
    [class*="st-key-toggle_"] button:hover,
    [data-testid="stFormSubmitButton"] button:hover,
    [data-testid="stButton"] button:hover {
        transform: translateY(-2px);
        filter: brightness(1.05);
        color: #fff;
        border: 0;
    }
    [class*="st-key-toggle_"] button[kind="secondary"] {
        background: linear-gradient(135deg, #42b883, #2c9c85);
        box-shadow: 0 4px 0 #24765f;
    }
    [data-testid="stAlert"] {
        border-radius: 16px;
    }
    @media (max-width: 640px) {
        [data-testid="stMainBlockContainer"] {
            padding: 1rem .8rem 3rem;
        }
        .market-sign {
            padding: 1.5rem 1rem;
        }
    }
    @media (prefers-reduced-motion: reduce) {
        .mission-light {
            animation: none;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="market-sign">
      <h1>🛒 수학 장보기</h1>
      <p>골라 담고, 직접 계산하고, 예산을 지켜봐요!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.session_state.setdefault("stage", "start")
st.session_state.setdefault("basket", [])
st.session_state.setdefault("wrong_answer", False)
st.session_state.setdefault("mission_order", [])
st.session_state.setdefault("mission_index", 0)
st.session_state.setdefault("mission_issues", [])
st.session_state.setdefault("mission_attempts", 0)

if st.session_state["stage"] == "start":
    st.subheader("장보기 시작하기")
    with st.form("start_form"):
        nickname = st.text_input("닉네임", max_chars=12, key="nickname_input")
        st.markdown("**캐릭터를 선택해 주세요**")
        avatar_columns = st.columns(2)
        for column, avatar_name in zip(avatar_columns, CHARACTERS):
            with column:
                st.markdown(
                    f'<div class="avatar-card">{AVATAR_ART[avatar_name]}'
                    f"<strong>{avatar_name}</strong></div>",
                    unsafe_allow_html=True,
                )
        character = st.radio(
            "캐릭터 선택",
            CHARACTERS,
            horizontal=True,
            label_visibility="collapsed",
            key="avatar_choice",
        )
        start_clicked = st.form_submit_button("시작하기", type="primary")

    if start_clicked:
        if not nickname.strip():
            st.error("닉네임을 입력해 주세요.")
        else:
            st.session_state["nickname"] = nickname.strip()
            st.session_state["character"] = character
            st.session_state["stage"] = "shopping"
            st.session_state["basket"] = []
            st.session_state["wrong_answer"] = False
            st.session_state["mission_order"] = random.sample(
                range(len(MISSIONS)),
                len(MISSIONS),
            )
            st.session_state["mission_index"] = 0
            st.session_state["mission_issues"] = []
            st.session_state["mission_attempts"] = 0
            st.rerun()

elif st.session_state["stage"] == "shopping":
    mission_index = st.session_state["mission_index"]
    mission_number = st.session_state["mission_order"][mission_index]
    mission = MISSIONS[mission_number]
    st.write(
        f"**{st.session_state['nickname']}**님, "
        f"{st.session_state['character']} 캐릭터를 선택했어요. 장보기를 시작해요!"
    )
    st.progress(mission_index / len(MISSIONS))
    st.markdown(
        f"""
        <div class="mission-card">
          <div class="mission-number">
            <span class="mission-light red"></span>
            <span class="mission-light"></span>
            🚨 긴급 미션 {mission_index + 1} / {len(MISSIONS)} — 목표를 맞춰라!
            <span class="mission-light"></span>
            <span class="mission-light red"></span>
          </div>
          <h2>{mission['title']}</h2>
          <p>{mission['story']}</p>
          <span class="mission-goal">🎯 미션 목표: {mission['goal']}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("1. 예산 확인")
    mission_budget = mission.get("budget", BUDGET)
    st.metric("🚨 이번 미션 예산", f"{mission_budget:,}원")
    st.info("장바구니 합계는 직접 계산해 보세요. 답을 확인하기 전까지 합계는 숨겨져요.")

    st.subheader("2. 물건 고르기")
    st.write("마트 선반에서 사고 싶은 물건을 골라 담아 보세요!")

    basket = st.session_state["basket"]
    for shelf_index, row_start in enumerate(range(0, len(PRODUCTS), 3)):
        shelf_products = PRODUCTS[row_start : row_start + 3]
        st.markdown(
            f'<div class="shelf-label">{SHELF_LABELS[shelf_index]}</div>',
            unsafe_allow_html=True,
        )
        with st.container(key=f"shelf_{row_start}"):
            columns = st.columns(3)
            for column, product in zip(columns, shelf_products):
                with column:
                    selected = product["id"] in basket
                    selected_class = " selected" if selected else ""
                    st.markdown(
                        f"""
                        <div class="product-card{selected_class}">
                          <div class="product-emoji">{product['emoji']}</div>
                          <div class="product-name">{product['name']}</div>
                          <div class="price-tag">{product['price']:,}원</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    button_label = "✅ 장바구니에서 빼기" if selected else "🛍️ 장바구니에 담기"
                    if st.button(button_label, key=f"toggle_{product['id']}"):
                        if selected:
                            basket.remove(product["id"])
                        else:
                            basket.append(product["id"])
                        st.session_state["wrong_answer"] = False
                        st.session_state["mission_issues"] = []
                        st.rerun()

    st.subheader("3. 장바구니 확인")
    selected_products = [product for product in PRODUCTS if product["id"] in basket]
    if selected_products:
        for product in selected_products:
            st.write(f"{product['emoji']} {product['name']}")
    else:
        st.caption("아직 담은 물건이 없어요.")

    st.subheader("4. 내가 계산한 합계 입력")
    with st.form("total_form"):
        answer = st.number_input(
            "장바구니에 담은 물건의 합계는 얼마인가요?",
            min_value=0,
            step=100,
            key=f"total_answer_{mission_index}",
        )
        check_clicked = st.form_submit_button("합계 확인", type="primary")

    if check_clicked:
        if not selected_products:
            st.error("먼저 물건을 하나 이상 담아 주세요.")
        else:
            actual_total = sum(product["price"] for product in selected_products)
            if int(answer) == actual_total:
                st.session_state["wrong_answer"] = False
                issues = get_mission_issues(mission, selected_products)
                st.session_state["mission_issues"] = issues
                if issues:
                    st.session_state["mission_attempts"] += 1
                else:
                    st.session_state["stage"] = "result"
                    st.rerun()
            else:
                st.session_state["wrong_answer"] = True
                st.session_state["mission_issues"] = []
                st.session_state["mission_attempts"] += 1
                st.rerun()

    if st.session_state["wrong_answer"]:
        st.warning("아직 맞지 않아요. 물건 가격을 다시 더해 보고 입력해 보세요.")
    if st.session_state["mission_issues"]:
        actual_total = sum(product["price"] for product in selected_products)
        st.warning("합계 계산은 맞았어요! 아래 미션 조건을 확인하고 장바구니를 고쳐 보세요.")
        st.write(
            f"현재 합계: **{actual_total:,}원** · "
            f"남은 예산: **{mission_budget - actual_total:,}원**"
        )
        for issue in st.session_state["mission_issues"]:
            st.write(f"• {issue}")

elif st.session_state["stage"] == "result":
    mission_index = st.session_state["mission_index"]
    mission_number = st.session_state["mission_order"][mission_index]
    mission = MISSIONS[mission_number]
    mission_budget = mission.get("budget", BUDGET)
    selected_products = [
        product for product in PRODUCTS if product["id"] in st.session_state["basket"]
    ]
    total_spent = sum(product["price"] for product in selected_products)
    difference = mission_budget - total_spent
    stars = max(1, 3 - min(st.session_state["mission_attempts"], 2))
    praise = {
        3: "완벽해요! 한 번에 미션을 성공했어요!",
        2: "잘했어요! 다시 생각해서 멋지게 성공했어요!",
        1: "포기하지 않고 끝까지 해냈어요!",
    }

    st.progress((mission_index + 1) / len(MISSIONS))
    st.subheader(f"미션 성공: {mission['title']}")
    st.success("합계를 정확하게 계산했어요!")
    st.markdown(f"## {'⭐' * stars}")
    st.info(praise[stars])
    if difference >= 0:
        st.success(f"예산 통과! {st.session_state['nickname']}님, 잘했어요!")
    else:
        st.error(f"예산 초과! 예산보다 {abs(difference):,}원 더 썼어요.")

    st.metric("쓴 돈", f"{total_spent:,}원")
    st.metric("남은 예산", f"{difference:,}원")
    st.write("장바구니에 담은 물건")
    for product in selected_products:
        st.write(f"{product['emoji']} {product['name']} — {product['price']:,}원")

    button_label = (
        "10개 미션 모두 완료!" if mission_index + 1 == len(MISSIONS) else "다음 미션 열기"
    )
    if st.button(button_label, type="primary"):
        if mission_index + 1 == len(MISSIONS):
            st.session_state["stage"] = "complete"
        else:
            st.session_state["mission_index"] += 1
            st.session_state["stage"] = "shopping"
            st.session_state["basket"] = []
            st.session_state["wrong_answer"] = False
            st.session_state["mission_issues"] = []
            st.session_state["mission_attempts"] = 0
        st.rerun()

elif st.session_state["stage"] == "complete":
    st.balloons()
    st.subheader("🎉 미션 올 클리어!")
    st.success(f"{st.session_state['nickname']}님, 긴급 장보기 미션 10개를 모두 완료했어요!")
    if st.button("새 미션 시작하기", type="primary"):
        for key in ("nickname", "character", "nickname_input", "avatar_choice"):
            if key in st.session_state:
                del st.session_state[key]
        for key in list(st.session_state.keys()):
            if key.startswith("total_answer_"):
                del st.session_state[key]
        st.session_state["stage"] = "start"
        st.session_state["basket"] = []
        st.session_state["wrong_answer"] = False
        st.session_state["mission_order"] = []
        st.session_state["mission_index"] = 0
        st.session_state["mission_issues"] = []
        st.session_state["mission_attempts"] = 0
        st.rerun()
