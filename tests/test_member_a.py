import service


def test_build_prompt_contains_info():
    prompt = service.build_prompt("Python 基礎筆記", "基礎", n=3)
    assert "3" in prompt
    assert "基礎" in prompt
    assert "Q:" in prompt
    assert "A:" in prompt
    assert "Python 基礎筆記" in prompt


def test_build_prompt_custom_count():
    prompt = service.build_prompt("課堂筆記", "入門", n=5)
    # 故意寫錯：實際是 5，先寫 99 讓 CI 亮紅燈
    assert "99" in prompt