from app import create_assessment


def test_assessment_requires_product_name():
    result = create_assessment("", "Internal AI application", "Support", True)
    assert "product name" in result.lower()


def test_assessment_requires_authorisation():
    result = create_assessment("Demo AI", "Third-party AI product", "Support", False)
    assert "authorisation" in result.lower()


def test_assessment_created_with_required_fields():
    result = create_assessment("Demo AI", "Internal AI application", "Support team", True)
    assert "Assessment workspace created" in result
    assert "Demo AI" in result
