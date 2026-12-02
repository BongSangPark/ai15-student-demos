import unittest

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

from chat_chain import ChatError, answer


class AnswerTest(unittest.TestCase):
    def test_compares_one_model_response(self):
        raw_json = '{ "answer": "설명", "example": "명령" }'
        calls = []

        def reply(prompt):
            calls.append([message.text for message in prompt.to_messages()])
            return AIMessage(content=raw_json)

        raw, parsed = answer(RunnableLambda(reply), "다음 질문", [("user", "첫 질문")])

        self.assertEqual(raw, raw_json)
        self.assertEqual(parsed, {"answer": "설명", "example": "명령"})
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][1:], ["첫 질문", "다음 질문"])

    def test_distinguishes_json_syntax_and_fields(self):
        cases = [
            ('{"answer": "설명", "example": "명령"', "JSON 문법"),
            ('{"answer": "설명", "example": "명령", "extra": NaN}', "JSON 문법"),
            ('[]', "JSON 객체"),
            ('{"answer": "설명"}', "example"),
            ('{"answer": 42, "example": "명령"}', "answer"),
            ('{"answer": "설명", "example": " "}', "example"),
        ]
        for raw_json, error in cases:
            with self.subTest(raw_json=raw_json), self.assertRaisesRegex(ChatError, error):
                model = RunnableLambda(lambda _: AIMessage(content=raw_json))
                answer(model, "질문")
