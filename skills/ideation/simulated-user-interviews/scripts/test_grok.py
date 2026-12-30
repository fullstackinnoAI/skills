import unittest
import os
from unittest.mock import patch
from grok_dispatch import dispatch, available


class DispatchTests(unittest.TestCase):
    def setUp(self):
        env={}
        self.seats=[{"id":"B%02d"%n,"anchor":"case"+str(n)} for n in range(1,6)]
        for row in self.seats:
            base="FSI_GROK_"+row["id"]
            env[base+"_KEY"]="local-test-value"
            env[base+"_URL"]="https://example.grok.com/test/"+row["id"]
        scope=patch.dict(os.environ,env,clear=True)
        scope.start()
        self.addCleanup(scope.stop)

    def test_isolation(self):
        self.assertEqual(available(),5)
        def fake(url,key,body):
            self.assertEqual(body["messages"],"case"+str(int(body["id"][1:])))
            self.assertTrue(url.endswith(body["id"]))
            if body["id"]=="B01": raise TimeoutError
            return 403 if body["id"]=="B02" else 200
        r=dispatch({"seats":self.seats},lambda d,s:s["anchor"],fake)
        self.assertEqual([x["status"] for x in r["receipts"]],
                         ["unknown","not_accepted"]+["accepted"]*3)
        self.assertNotIn("local-test-value",str(r))
        self.assertNotIn("results",r)

    def test_atomic_preflight(self):
        for bad in ("","http://example.grok.com/hook", "https://grok.com.invalid/hook",
                    os.environ["FSI_GROK_B01_URL"]):
            os.environ["FSI_GROK_B05_URL"]=bad
            with self.assertRaises(ValueError):
                dispatch({"seats":self.seats},lambda d,s:[],lambda *a:self.fail())
if __name__ == "__main__":
    unittest.main()
