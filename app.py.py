
import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000/diagnose"


st.set_page_config(
    page_title="FixMate AI",
    page_icon="🧺",
    layout="centered"
)


st.markdown(
    """
    <style>
        html, body, [class*="css"] {
            direction: rtl;
            text-align: right;
        }

        .main-title {
            text-align: center;
            font-size: 42px;
            font-weight: 800;
            margin-bottom: 5px;
        }

        .sub-title {
            text-align: center;
            font-size: 18px;
            color: #666;
            margin-bottom: 30px;
        }

        .info-card {
            border: 1px solid #dddddd;
            border-radius: 14px;
            padding: 18px;
            margin-top: 15px;
            background-color: rgba(128, 128, 128, 0.05);
        }

        .source-card {
            border-radius: 10px;
            padding: 12px;
            margin-top: 10px;
            background-color: rgba(128, 128, 128, 0.08);
        }

        .stTextArea textarea {
            direction: rtl;
            text-align: right;
            font-size: 17px;
        }

        div.stButton > button {
            width: 100%;
            font-size: 18px;
            font-weight: bold;
            border-radius: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True
)


st.markdown(
    '<div class="main-title">🧺 FixMate AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="sub-title">
        مساعد ذكي لتشخيص أعطال غسالات Samsung وLG
    </div>
    """,
    unsafe_allow_html=True
)


with st.expander("أمثلة للأسئلة"):
    st.markdown(
        """
        - غسالة سامسونج ظهر فيها كود 4C ومش بتسحب مية  
        - غسالة LG مش بتصرف المية وظهر كود OE  
        - غسالة LG ظهر فيها كود UE وبتتهز جامد  
        - غسالة سامسونج بتطلع دخان وفي ريحة شياط من الفيشة  
        """
    )


question = st.text_area(
    "اكتبي وصف المشكلة:",
    placeholder=(
        "مثال: غسالة سامسونج ظهر فيها كود 4C "
        "ومش بتسحب مية"
    ),
    height=130
)


diagnose_button = st.button(
    "تشخيص المشكلة 🔍",
    type="primary"
)


if diagnose_button:

    if not question.strip():
        st.warning(
            "من فضلك اكتبي وصف المشكلة أولًا."
        )

    else:
        try:
            with st.spinner(
                "FixMate بيحلل المشكلة..."
            ):
                response = requests.post(
                    API_URL,
                    json={
                        "question": question.strip()
                    },
                    timeout=300
                )

            if response.status_code != 200:
                st.error(
                    f"حدث خطأ في الاتصال: "
                    f"{response.status_code}"
                )

            else:
                result = response.json()

                if not result.get("success"):
                    st.error(
                        result.get(
                            "error",
                            "حدث خطأ غير معروف."
                        )
                    )

                else:
                    output = result[
                        "structured_output"
                    ]

                    response_type = output.get(
                        "response_type"
                    )

                    if response_type == "safety":
                        st.error(
                            "⚠️ تم اكتشاف حالة خطرة"
                        )

                    elif response_type == "fault":
                        st.success(
                            "✅ تم العثور على تشخيص مناسب"
                        )

                    else:
                        st.warning(
                            "مطلوب معلومات إضافية"
                        )

                    st.markdown("### النتيجة")

                    st.markdown(
                        result["displayed_answer"]
                    )

                    if response_type == "fault":
                        st.markdown("---")
                        st.markdown(
                            "### معلومات العطل"
                        )

                        col1, col2 = st.columns(2)

                        with col1:
                            st.metric(
                                "الشركة",
                                output.get(
                                    "brand"
                                ) or "غير محددة"
                            )

                        with col2:
                            st.metric(
                                "كود العطل",
                                output.get(
                                    "error_code"
                                ) or "غير موجود"
                            )

                        st.write(
                            "**مستوى الخطورة:**",
                            output.get(
                                "risk_level"
                            ) or "غير محدد"
                        )

                        home_action = (
                            "مسموح"
                            if output.get(
                                "home_action_allowed"
                            )
                            else "غير مسموح"
                        )

                        technician = (
                            "نعم"
                            if output.get(
                                "technician_required"
                            )
                            else "لا"
                        )

                        st.write(
                            "**الفحص المنزلي:**",
                            home_action
                        )

                        st.write(
                            "**طلب فني عند استمرار المشكلة:**",
                            technician
                        )

                    elif response_type == "safety":
                        st.markdown("---")
                        st.markdown(
                            "### معلومات الأمان"
                        )

                        danger_signs = output.get(
                            "detected_danger_signs",
                            []
                        )

                        if danger_signs:
                            st.write(
                                "**علامات الخطر:**",
                                "، ".join(
                                    danger_signs
                                )
                            )

                        st.write(
                            "**مستوى الخطورة:**",
                            output.get(
                                "risk_level"
                            ) or "غير محدد"
                        )

                        st.write(
                            "**الفحص المنزلي:** غير مسموح"
                        )

                        st.write(
                            "**طلب فني:** نعم"
                        )

                    source_id = output.get(
                        "source_id"
                    )

                    if source_id:
                        with st.expander(
                            "عرض المصدر المستخدم"
                        ):
                            st.write(
                                "معرف المصدر:",
                                source_id
                            )

                            sources = result.get(
                                "sources",
                                []
                            )

                            if sources:
                                st.json(
                                    sources[0]
                                )

        except requests.exceptions.ConnectionError:
            st.error(
                "تعذر الاتصال بـFixMate API. "
                "تأكدي أن خلية تشغيل الـAPI ما زالت تعمل."
            )

        except requests.exceptions.Timeout:
            st.error(
                "استغرق التشخيص وقتًا طويلًا. "
                "حاولي مرة أخرى."
            )

        except Exception as error:
            st.error(
                f"حدث خطأ: {error}"
            )


st.markdown("---")

st.caption(
    "FixMate AI يقدم إرشادات أولية فقط، "
    "ولا يغني عن فني الصيانة في الحالات الخطرة."
)
