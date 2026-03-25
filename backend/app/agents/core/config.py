"""Agents配置管理"""
import os
from typing import Optional, Dict, Any
from pydantic import BaseModel
class Config(BaseModel):
    """配置类"""
    
    # LLM配置
    default_model: str = "Pro/MiniMaxAI/MiniMax-M2.5"
    default_provider: str = "siliconflow"
    temperature: float = 0.7
    max_tokens: Optional[int] = 4096
    
    # 系统配置
    debug: bool = False
    log_level: str = "INFO"
    
    # 其他配置
    max_history_length: int = 100
    
    @classmethod
    def from_env(cls) -> "Config":
        """从环境变量创建配置"""
        # 直接从环境变量读取配置
        return cls(
            default_model=os.getenv("LLM_MODEL_ID", "Pro/MiniMaxAI/MiniMax-M2.5"),
            default_provider=os.getenv("DEFAULT_PROVIDER", "siliconflow"),
            debug=os.getenv("DEBUG", "false").lower() == "true",
            log_level=os.getenv("LOG_LEVEL", "INFO"),
            temperature=float(os.getenv("TEMPERATURE", "0.7")),
            max_tokens=int(os.getenv("MAX_TOKENS")) if os.getenv("MAX_TOKENS") else 4096,
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return self.dict()