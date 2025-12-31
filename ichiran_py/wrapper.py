import subprocess
import json
import logging
import shlex
from typing import Optional, Dict, Any, Union, List

logger = logging.getLogger(__name__)

class Ichiran:
    def __init__(self, cli_path: str = "ichiran-cli"):
        self.cli_path = cli_path

    def _run(self, args: List[str]) -> str:
        cmd = [self.cli_path] + args
        # shlex.join is available in Python 3.8+
        # Use a compatible implementation for Python 3.7
        cmd_str = " ".join(shlex.quote(arg) for arg in cmd)
        logger.debug(f"Running command: {cmd_str}")
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            logger.error(f"ichiran-cli failed with return code {e.returncode}")
            logger.error(f"stderr: {e.stderr}")
            raise e
        except FileNotFoundError:
            logger.error(f"ichiran-cli not found at {self.cli_path}")
            raise

    def romanize(self, text: str, with_info: bool = False) -> str:
        """
        Romanizes the input text.

        Args:
            text: The Japanese text to romanize.
            with_info: If True, prints dictionary info (note: CLI prints this to stdout,
                       this wrapper returns the stdout string).
        """
        args = []
        if with_info:
            args.append("-i")

        # Use -- to separate flags from arguments, protecting against texts starting with -
        args.append("--")
        args.append(text)
        return self._run(args)

    def romanize_full(self, text: str, limit: Optional[int] = None) -> List[Union[str, list]]:
        """
        Returns full split info as a list of segments.

        Args:
            text: The Japanese text to analyze.
            limit: Limit segmentations to the specified number.

        Returns:
             A list where each element is either a string (for non-word segments)
             or a list of word candidates (for word segments).
        """
        args = ["-f"]
        if limit is not None:
            args.extend(["-l", str(limit)])

        args.append("--")
        args.append(text)
        output = self._run(args)
        try:
            return json.loads(output)
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON output: {output}")
            raise e

    def eval(self, expression: str) -> str:
        """
        Evaluate arbitrary Lisp expression.

        Args:
            expression: The Lisp expression to evaluate.
        """
        args = ["-e", "--", expression]
        return self._run(args)
