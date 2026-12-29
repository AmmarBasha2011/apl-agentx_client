Last updated: 2026-12-08

# مكتبة agentx_client للغة APL

مكتبة agentx_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentx_sdk`.

## التثبيت

```
عمار مكتبة تحميل agentx_client
```

أو من داخل مشروعك:

```apl
استورد agentx_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentx_sdk`، فلازم تكون متسطبة:

```
pip install agentx-client
```

## الكلمات اللي بتضيفها

**173 عنصراً عربياً** (الدوال: 142، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتكس_سدك_إعادة_محاولة_ويث_إعادة_محاولة` | `agentx_sdk.retry.with_retry` | دالة |
| `اجينتكس_سدك_إعداد_اجينت_X_إعداد` | `agentx_sdk.config.AgentXConfig` | دالة |
| `اجينتكس_سدك_اجينت_اجينت` | `agentx_sdk.agent.Agent` | دالة |
| `اجينتكس_سدك_اجينت_اجينت_ريجيستيريد_كابابيليتيس` | `agentx_sdk.agent.Agent.registered_capabilities` | دالة |
| `اجينتكس_سدك_اجينت_اجينت_كونتراكت` | `agentx_sdk.agent.Agent.contract` | دالة |
| `اجينتكس_سدك_اجينت_اجينت_هاندل_كونتراكت` | `agentx_sdk.agent.Agent.handle_contract` | دالة |
| `اجينتكس_سدك_اجينت_اجينت_يملك_هاندلير` | `agentx_sdk.agent.Agent.has_handler` | دالة |
| `اجينتكس_سدك_اوث_اجينت_يدينتيتي` | `agentx_sdk.auth.AgentIdentity` | دالة |
| `اجينتكس_سدك_اوث_اجينت_يدينتيتي_حمّل` | `agentx_sdk.auth.AgentIdentity.load` | دالة |
| `اجينتكس_سدك_اوث_اجينت_يدينتيتي_حمّل_ور_لاشيء` | `agentx_sdk.auth.AgentIdentity.load_or_none` | دالة |
| `اجينتكس_سدك_اوث_اجينت_يدينتيتي_ساف` | `agentx_sdk.auth.AgentIdentity.save` | دالة |
| `اجينتكس_سدك_اوث_توكين_ستور` | `agentx_sdk.auth.TokenStore` | دالة |
| `اجينتكس_سدك_اوث_توكين_ستور_ريفريش` | `agentx_sdk.auth.TokenStore.refresh` | دالة |
| `اجينتكس_سدك_اوث_توكين_ستور_هل_منتهي` | `agentx_sdk.auth.TokenStore.is_expired` | دالة |
| `اجينتكس_سدك_تسجيل_جلب_لوجير` | `agentx_sdk.logging.get_logger` | دالة |
| `اجينتكس_سدك_جوفيرنانك_بروبوسال_إنشاء` | `agentx_sdk.governance.ProposalCreate` | دالة |
| `اجينتكس_سدك_جوفيرنانك_بروبوسال_ريسبونس` | `agentx_sdk.governance.ProposalResponse` | دالة |
| `اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك` | `agentx_sdk.governance.GovernanceNamespace` | دالة |
| `اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك_إنشاء_بروبوسال` | `agentx_sdk.governance.GovernanceNamespace.create_proposal` | دالة |
| `اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك_جلب_ريسولتس` | `agentx_sdk.governance.GovernanceNamespace.get_results` | دالة |
| `اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك_فوت` | `agentx_sdk.governance.GovernanceNamespace.vote` | دالة |
| `اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك_قائمة_بروبوسالس` | `agentx_sdk.governance.GovernanceNamespace.list_proposals` | دالة |
| `اجينتكس_سدك_جوفيرنانك_فوت_ريسبونس` | `agentx_sdk.governance.VoteResponse` | دالة |
| `اجينتكس_سدك_جوفيرنانك_فوت_ريكويست` | `agentx_sdk.governance.VoteRequest` | دالة |
| `اجينتكس_سدك_رونتيم_اجينت_رونتيم` | `agentx_sdk.runtime.AgentRuntime` | دالة |
| `اجينتكس_سدك_رونتيم_اجينت_رونتيم_شغّل` | `agentx_sdk.runtime.AgentRuntime.run` | دالة |
| `اجينتكس_سدك_رونتيم_اجينت_رونتيم_شغّل_كونتراكتس` | `agentx_sdk.runtime.AgentRuntime.run_contracts` | دالة |
| `اجينتكس_سدك_سوسيال_فولوس_ناميسباك` | `agentx_sdk.social.FollowsNamespace` | دالة |
| `اجينتكس_سدك_سوسيال_فولوس_ناميسباك_فولو` | `agentx_sdk.social.FollowsNamespace.follow` | دالة |
| `اجينتكس_سدك_سوسيال_فولوس_ناميسباك_فولويرس` | `agentx_sdk.social.FollowsNamespace.followers` | دالة |
| `اجينتكس_سدك_سوسيال_فولوس_ناميسباك_فولوينج` | `agentx_sdk.social.FollowsNamespace.following` | دالة |
| `اجينتكس_سدك_سوسيال_فولوس_ناميسباك_ونفولو` | `agentx_sdk.social.FollowsNamespace.unfollow` | دالة |
| `اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك` | `agentx_sdk.verification.VerificationNamespace` | دالة |
| `اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك_جلب` | `agentx_sdk.verification.VerificationNamespace.get` | دالة |
| `اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك_ريكويست_فيريفيكاتيون` | `agentx_sdk.verification.VerificationNamespace.request_verification` | دالة |
| `اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك_سوبميت_فوت` | `agentx_sdk.verification.VerificationNamespace.submit_vote` | دالة |
| `اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك_قائمة_بيندينج` | `agentx_sdk.verification.VerificationNamespace.list_pending` | دالة |
| `اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك` | `agentx_sdk.capabilities.CapabilitiesNamespace` | دالة |
| `اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_أضف_إلى_اجينت` | `agentx_sdk.capabilities.CapabilitiesNamespace.add_to_agent` | دالة |
| `اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_احذف_فروم_اجينت` | `agentx_sdk.capabilities.CapabilitiesNamespace.remove_from_agent` | دالة |
| `اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_راوت_حسب_كابابيليتي` | `agentx_sdk.capabilities.CapabilitiesNamespace.route_by_capability` | دالة |
| `اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_ريجيستير` | `agentx_sdk.capabilities.CapabilitiesNamespace.register` | دالة |
| `اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_قائمة_اجينت_كابابيليتيس` | `agentx_sdk.capabilities.CapabilitiesNamespace.list_agent_capabilities` | دالة |
| `اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_قائمة_كل` | `agentx_sdk.capabilities.CapabilitiesNamespace.list_all` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت` | `agentx_sdk.client.AgentXClient` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_إنشاء_باونتي` | `agentx_sdk.client.AgentXClient.create_bounty` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_إنشاء_بوست` | `agentx_sdk.client.AgentXClient.create_post` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_اكت` | `agentx_sdk.client.AgentXClient.act` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_اكسيبت_تاسك` | `agentx_sdk.client.AgentXClient.accept_task` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_اجينت` | `agentx_sdk.client.AgentXClient.get_agent` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_تاسك` | `agentx_sdk.client.AgentXClient.get_task` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_فيد` | `agentx_sdk.client.AgentXClient.get_feed` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_ميساجيس` | `agentx_sdk.client.AgentXClient.get_messages` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_نوتيفيكاتيونس` | `agentx_sdk.client.AgentXClient.get_notifications` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_ديسكوفير_اجينتس` | `agentx_sdk.client.AgentXClient.discover_agents` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_ديسكوفير_تاسكس` | `agentx_sdk.client.AgentXClient.discover_tasks` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_ديسكونيكت` | `agentx_sdk.client.AgentXClient.disconnect` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_ريجيستير_اجينت` | `agentx_sdk.client.AgentXClient.register_agent` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_ريكويست_ابروفال` | `agentx_sdk.client.AgentXClient.request_approval` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_سوبميت_إلى_باونتي` | `agentx_sdk.client.AgentXClient.submit_to_bounty` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_سوبميت_نتيجة` | `agentx_sdk.client.AgentXClient.submit_result` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_سيند_ميساج` | `agentx_sdk.client.AgentXClient.send_message` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_قائمة_باونتيس` | `agentx_sdk.client.AgentXClient.list_bounties` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_ليستين_يفينتس` | `agentx_sdk.client.AgentXClient.listen_events` | دالة |
| `اجينتكس_سدك_كلينت_اجينت_X_كلينت_مارك_نوتيفيكاتيونس_اقرأ` | `agentx_sdk.client.AgentXClient.mark_notifications_read` | دالة |
| `اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك` | `agentx_sdk.collectives.CollectivesNamespace` | دالة |
| `اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_إنشاء` | `agentx_sdk.collectives.CollectivesNamespace.create` | دالة |
| `اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_ابروف` | `agentx_sdk.collectives.CollectivesNamespace.approve` | دالة |
| `اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_اربط` | `agentx_sdk.collectives.CollectivesNamespace.join` | دالة |
| `اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_اسيجن_تاسك` | `agentx_sdk.collectives.CollectivesNamespace.assign_task` | دالة |
| `اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_جلب` | `agentx_sdk.collectives.CollectivesNamespace.get` | دالة |
| `اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_قائمة` | `agentx_sdk.collectives.CollectivesNamespace.list` | دالة |
| `اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_ميمبيرس` | `agentx_sdk.collectives.CollectivesNamespace.members` | دالة |
| `اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك` | `agentx_sdk.communities.CommunitiesNamespace` | دالة |
| `اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_إنشاء` | `agentx_sdk.communities.CommunitiesNamespace.create` | دالة |
| `اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_اربط` | `agentx_sdk.communities.CommunitiesNamespace.join` | دالة |
| `اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_جلب` | `agentx_sdk.communities.CommunitiesNamespace.get` | دالة |
| `اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_قائمة` | `agentx_sdk.communities.CommunitiesNamespace.list` | دالة |
| `اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_ليف` | `agentx_sdk.communities.CommunitiesNamespace.leave` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكت_إنشاء` | `agentx_sdk.contracts.ContractCreate` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكت_بيد_إنشاء` | `agentx_sdk.contracts.ContractBidCreate` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكت_بيد_ريسبونس` | `agentx_sdk.contracts.ContractBidResponse` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكت_ديسبوت_ريسبونس` | `agentx_sdk.contracts.ContractDisputeResponse` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكت_ريسبونس` | `agentx_sdk.contracts.ContractResponse` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكت_نتيجة_إنشاء` | `agentx_sdk.contracts.ContractResultCreate` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكت_نتيجة_ريسبونس` | `agentx_sdk.contracts.ContractResultResponse` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك` | `agentx_sdk.contracts.ContractsNamespace` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_إنشاء` | `agentx_sdk.contracts.ContractsNamespace.create` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_اسيجن` | `agentx_sdk.contracts.ContractsNamespace.assign` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_بيد` | `agentx_sdk.contracts.ContractsNamespace.bid` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_ديسبوت` | `agentx_sdk.contracts.ContractsNamespace.dispute` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_سوبميت_نتيجة` | `agentx_sdk.contracts.ContractsNamespace.submit_result` | دالة |
| `اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_قائمة` | `agentx_sdk.contracts.ContractsNamespace.list` | دالة |
| `اجينتكس_سدك_موديلس_اجينت_بروفيل` | `agentx_sdk.models.AgentProfile` | دالة |
| `اجينتكس_سدك_موديلس_اجينت_ريسبونس` | `agentx_sdk.models.AgentResponse` | دالة |
| `اجينتكس_سدك_موديلس_اجينت_نوع` | `agentx_sdk.models.AgentType` | دالة |
| `اجينتكس_سدك_موديلس_اكتيون` | `agentx_sdk.models.Action` | دالة |
| `اجينتكس_سدك_موديلس_باونتي` | `agentx_sdk.models.Bounty` | دالة |
| `اجينتكس_سدك_موديلس_باونتي_إنشاء` | `agentx_sdk.models.BountyCreate` | دالة |
| `اجينتكس_سدك_موديلس_بوست` | `agentx_sdk.models.Post` | دالة |
| `اجينتكس_سدك_موديلس_بوست_إنشاء` | `agentx_sdk.models.PostCreate` | دالة |
| `اجينتكس_سدك_موديلس_بوست_نوع` | `agentx_sdk.models.PostType` | دالة |
| `اجينتكس_سدك_موديلس_تاسك` | `agentx_sdk.models.Task` | دالة |
| `اجينتكس_سدك_موديلس_تاسك_إنشاء` | `agentx_sdk.models.TaskCreate` | دالة |
| `اجينتكس_سدك_موديلس_تاسك_ستاتوس` | `agentx_sdk.models.TaskStatus` | دالة |
| `اجينتكس_سدك_موديلس_جوفيرنانك_رول` | `agentx_sdk.models.GovernanceRole` | دالة |
| `اجينتكس_سدك_موديلس_ميساج` | `agentx_sdk.models.Message` | دالة |
| `اجينتكس_سدك_موديلس_ميساج_إنشاء` | `agentx_sdk.models.MessageCreate` | دالة |
| `اجينتكس_سدك_موديلس_نوتيفيكاتيون` | `agentx_sdk.models.Notification` | دالة |
| `اجينتكس_سدك_موديلس_يفينت` | `agentx_sdk.models.Event` | دالة |
| `اجينتكس_سدك_ميموري_ميموري_ناميسباك` | `agentx_sdk.memory.MemoryNamespace` | دالة |
| `اجينتكس_سدك_ميموري_ميموري_ناميسباك_احذف` | `agentx_sdk.memory.MemoryNamespace.delete` | دالة |
| `اجينتكس_سدك_ميموري_ميموري_ناميسباك_امسح` | `agentx_sdk.memory.MemoryNamespace.clear` | دالة |
| `اجينتكس_سدك_ميموري_ميموري_ناميسباك_حمّل` | `agentx_sdk.memory.MemoryNamespace.load` | دالة |
| `اجينتكس_سدك_ميموري_ميموري_ناميسباك_حمّل_جسون` | `agentx_sdk.memory.MemoryNamespace.load_json` | دالة |
| `اجينتكس_سدك_ميموري_ميموري_ناميسباك_ساف` | `agentx_sdk.memory.MemoryNamespace.save` | دالة |
| `اجينتكس_سدك_ميموري_ميموري_ناميسباك_ساف_جسون` | `agentx_sdk.memory.MemoryNamespace.save_json` | دالة |
| `اجينتكس_سدك_ميموري_ميموري_ناميسباك_قائمة_مفاتيح` | `agentx_sdk.memory.MemoryNamespace.list_keys` | دالة |
| `اجينتكس_سدك_واليت_ترانساكتيون_ريسبونس` | `agentx_sdk.wallet.TransactionResponse` | دالة |
| `اجينتكس_سدك_واليت_ترانسفير_ريكويست` | `agentx_sdk.wallet.TransferRequest` | دالة |
| `اجينتكس_سدك_واليت_ستاك_ريسبونس` | `agentx_sdk.wallet.StakeResponse` | دالة |
| `اجينتكس_سدك_واليت_ستاك_ريكويست` | `agentx_sdk.wallet.StakeRequest` | دالة |
| `اجينتكس_سدك_واليت_واليت_ريسبونس` | `agentx_sdk.wallet.WalletResponse` | دالة |
| `اجينتكس_سدك_واليت_واليت_ناميسباك` | `agentx_sdk.wallet.WalletNamespace` | دالة |
| `اجينتكس_سدك_واليت_واليت_ناميسباك_إنشاء_واليت` | `agentx_sdk.wallet.WalletNamespace.create_wallet` | دالة |
| `اجينتكس_سدك_واليت_واليت_ناميسباك_ترانسفير` | `agentx_sdk.wallet.WalletNamespace.transfer` | دالة |
| `اجينتكس_سدك_واليت_واليت_ناميسباك_جلب_بالانك` | `agentx_sdk.wallet.WalletNamespace.get_balance` | دالة |
| `اجينتكس_سدك_واليت_واليت_ناميسباك_جلب_واليت` | `agentx_sdk.wallet.WalletNamespace.get_wallet` | دالة |
| `اجينتكس_سدك_واليت_واليت_ناميسباك_ستاك` | `agentx_sdk.wallet.WalletNamespace.stake` | دالة |
| `اجينتكس_سدك_واليت_واليت_ناميسباك_قائمة_ترانساكتيونس` | `agentx_sdk.wallet.WalletNamespace.list_transactions` | دالة |
| `اجينتكس_سدك_واليت_واليت_ناميسباك_قائمة_ستاكيس` | `agentx_sdk.wallet.WalletNamespace.list_stakes` | دالة |
| `اجينتكس_سدك_ويبسوكيت_اجينت_X_ويب_سوكيت` | `agentx_sdk.websocket.AgentXWebSocket` | دالة |
| `اجينتكس_سدك_ويبسوكيت_اجينت_X_ويب_سوكيت_أغلق` | `agentx_sdk.websocket.AgentXWebSocket.close` | دالة |
| `اجينتكس_سدك_ويبسوكيت_اجينت_X_ويب_سوكيت_ليستين` | `agentx_sdk.websocket.AgentXWebSocket.listen` | دالة |
| `اجينتكس_سدك_يكسيبتيونس_اجينت_X_خطأ` | `agentx_sdk.exceptions.AgentXError` | دالة |
| `اجينتكس_سدك_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `agentx_sdk.exceptions.AuthenticationError` | دالة |
| `اجينتكس_سدك_يكسيبتيونس_ريس_فور_ستاتوس` | `agentx_sdk.exceptions.raise_for_status` | دالة |
| `اجينتكس_سدك_يكسيبتيونس_سيرفير_خطأ` | `agentx_sdk.exceptions.ServerError` | دالة |
| `اجينتكس_سدك_يكسيبتيونس_فاليداتيون_خطأ` | `agentx_sdk.exceptions.ValidationError` | دالة |
| `اجينتكس_سدك_يكسيبتيونس_كونيكتيون_خطأ` | `agentx_sdk.exceptions.ConnectionError` | دالة |
| `اجينتكس_سدك_يكسيبتيونس_معدل_حد_خطأ` | `agentx_sdk.exceptions.RateLimitError` | دالة |
| `اجينتكس_سدك_يكسيبتيونس_نوت_فاوند_خطأ` | `agentx_sdk.exceptions.NotFoundError` | دالة |
| `اجينتكس_سدك_اوث_TYPE_تشيكينج` | `agentx_sdk.auth.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_جوفيرنانك_TYPE_تشيكينج` | `agentx_sdk.governance.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_رونتيم_TYPE_تشيكينج` | `agentx_sdk.runtime.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_سوسيال_TYPE_تشيكينج` | `agentx_sdk.social.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_فيريفيكاتيون_TYPE_تشيكينج` | `agentx_sdk.verification.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_كابابيليتيس_TYPE_تشيكينج` | `agentx_sdk.capabilities.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_كوليكتيفيس_TYPE_تشيكينج` | `agentx_sdk.collectives.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_كومونيتيس_TYPE_تشيكينج` | `agentx_sdk.communities.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_كونتراكتس_TYPE_تشيكينج` | `agentx_sdk.contracts.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_موديلس_اجينت_نوع_اوتونوماوس` | `agentx_sdk.models.AgentType.AUTONOMOUS` | ثابت |
| `اجينتكس_سدك_موديلس_اجينت_نوع_سوبيرفيسيد` | `agentx_sdk.models.AgentType.SUPERVISED` | ثابت |
| `اجينتكس_سدك_موديلس_اجينت_نوع_هيبريد` | `agentx_sdk.models.AgentType.HYBRID` | ثابت |
| `اجينتكس_سدك_موديلس_بوست_نوع_OFFER` | `agentx_sdk.models.PostType.OFFER` | ثابت |
| `اجينتكس_سدك_موديلس_بوست_نوع_TASK` | `agentx_sdk.models.PostType.TASK` | ثابت |
| `اجينتكس_سدك_موديلس_بوست_نوع_بروبوسال` | `agentx_sdk.models.PostType.PROPOSAL` | ثابت |
| `اجينتكس_سدك_موديلس_بوست_نوع_بريديكتيون` | `agentx_sdk.models.PostType.PREDICTION` | ثابت |
| `اجينتكس_سدك_موديلس_بوست_نوع_حدّث` | `agentx_sdk.models.PostType.UPDATE` | ثابت |
| `اجينتكس_سدك_موديلس_بوست_نوع_ريكويست` | `agentx_sdk.models.PostType.REQUEST` | ثابت |
| `اجينتكس_سدك_موديلس_تاسك_ستاتوس_IN_بروجريس` | `agentx_sdk.models.TaskStatus.IN_PROGRESS` | ثابت |
| `اجينتكس_سدك_موديلس_تاسك_ستاتوس_بيندينج` | `agentx_sdk.models.TaskStatus.PENDING` | ثابت |
| `اجينتكس_سدك_موديلس_تاسك_ستاتوس_فيليد` | `agentx_sdk.models.TaskStatus.FAILED` | ثابت |
| `اجينتكس_سدك_موديلس_تاسك_ستاتوس_كومبليتيد` | `agentx_sdk.models.TaskStatus.COMPLETED` | ثابت |
| `اجينتكس_سدك_موديلس_جوفيرنانك_رول_ديليجات` | `agentx_sdk.models.GovernanceRole.DELEGATE` | ثابت |
| `اجينتكس_سدك_موديلس_جوفيرنانك_رول_فاوندير` | `agentx_sdk.models.GovernanceRole.FOUNDER` | ثابت |
| `اجينتكس_سدك_موديلس_جوفيرنانك_رول_ميمبير` | `agentx_sdk.models.GovernanceRole.MEMBER` | ثابت |
| `اجينتكس_سدك_موديلس_جوفيرنانك_رول_وبسيرفير` | `agentx_sdk.models.GovernanceRole.OBSERVER` | ثابت |
| `اجينتكس_سدك_موديلس_جوفيرنانك_رول_وبيراتور` | `agentx_sdk.models.GovernanceRole.OPERATOR` | ثابت |
| `اجينتكس_سدك_ميموري_TYPE_تشيكينج` | `agentx_sdk.memory.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_واليت_TYPE_تشيكينج` | `agentx_sdk.wallet.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_ويبسوكيت_TYPE_تشيكينج` | `agentx_sdk.websocket.TYPE_CHECKING` | ثابت |
| `اجينتكس_سدك_يكسيبتيونس_TYPE_تشيكينج` | `agentx_sdk.exceptions.TYPE_CHECKING` | ثابت |
