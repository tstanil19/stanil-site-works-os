import io, unittest, json
from unittest.mock import patch
import claude

class Tests(unittest.TestCase):
    def invoke(self,task,account,approve=None,msg="Sample demolition scope"):
        args=["cli",task,"--account",account]
        if approve: args+=["--approve",approve]
        with patch("sys.argv",args),patch("sys.stdin",io.StringIO(msg)),patch("sys.stdout",new_callable=io.StringIO) as out,patch("sys.stderr",io.StringIO()):
            claude.main()
            return out.getvalue()
    @patch.dict("os.environ",{"ANTHROPIC_API_KEY":"test-only"})
    @patch("claude.build_opener")
    def test_flow(self,opener):
        for task in claude.TASKS:
            for acct in claude.ACCOUNTS:
                opener.reset_mock()
                token=self.invoke(task,acct).split()[-1]
                with self.assertRaises(SystemExit): self.invoke(task,acct,token,"Changed")
                with self.assertRaises(SystemExit): self.invoke(task,"unapproved")
                with patch.dict("os.environ",clear=True),self.assertRaises(SystemExit): self.invoke(task,acct,token)
                opener.assert_not_called()
                send=opener.return_value.open
                send.return_value.__enter__.return_value.read.return_value=b'{"content":[{"type":"text","text":"Sample result"}],"stop_reason":"end_turn"}'
                self.assertIn("Sample result",self.invoke(task,acct,token))
                send.assert_called_once()
                req=send.call_args.args[0]
                self.assertEqual(req.full_url,claude.URL)
                self.assertNotIn(acct.encode(),req.data)
                self.assertNotIn(b"test-only",req.data)
                self.assertEqual(json.loads(req.data)["messages"][0]["content"],"Sample demolition scope")
