"""مولّد تلقائياً — مكتبة agentx_client لـ APL.

مكتبة agentx_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentx_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTX_CLIENT_FUNCS = {
    "اجينتكس_سدك_إعادة_محاولة_ويث_إعادة_محاولة": "agentx_sdk.retry.with_retry",
    "اجينتكس_سدك_إعداد_اجينت_X_إعداد": "agentx_sdk.config.AgentXConfig",
    "اجينتكس_سدك_اجينت_اجينت": "agentx_sdk.agent.Agent",
    "اجينتكس_سدك_اجينت_اجينت_ريجيستيريد_كابابيليتيس": "agentx_sdk.agent.Agent.registered_capabilities",
    "اجينتكس_سدك_اجينت_اجينت_كونتراكت": "agentx_sdk.agent.Agent.contract",
    "اجينتكس_سدك_اجينت_اجينت_هاندل_كونتراكت": "agentx_sdk.agent.Agent.handle_contract",
    "اجينتكس_سدك_اجينت_اجينت_يملك_هاندلير": "agentx_sdk.agent.Agent.has_handler",
    "اجينتكس_سدك_اوث_اجينت_يدينتيتي": "agentx_sdk.auth.AgentIdentity",
    "اجينتكس_سدك_اوث_اجينت_يدينتيتي_حمّل": "agentx_sdk.auth.AgentIdentity.load",
    "اجينتكس_سدك_اوث_اجينت_يدينتيتي_حمّل_ور_لاشيء": "agentx_sdk.auth.AgentIdentity.load_or_none",
    "اجينتكس_سدك_اوث_اجينت_يدينتيتي_ساف": "agentx_sdk.auth.AgentIdentity.save",
    "اجينتكس_سدك_اوث_توكين_ستور": "agentx_sdk.auth.TokenStore",
    "اجينتكس_سدك_اوث_توكين_ستور_ريفريش": "agentx_sdk.auth.TokenStore.refresh",
    "اجينتكس_سدك_اوث_توكين_ستور_هل_منتهي": "agentx_sdk.auth.TokenStore.is_expired",
    "اجينتكس_سدك_تسجيل_جلب_لوجير": "agentx_sdk.logging.get_logger",
    "اجينتكس_سدك_جوفيرنانك_بروبوسال_إنشاء": "agentx_sdk.governance.ProposalCreate",
    "اجينتكس_سدك_جوفيرنانك_بروبوسال_ريسبونس": "agentx_sdk.governance.ProposalResponse",
    "اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك": "agentx_sdk.governance.GovernanceNamespace",
    "اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك_إنشاء_بروبوسال": "agentx_sdk.governance.GovernanceNamespace.create_proposal",
    "اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك_جلب_ريسولتس": "agentx_sdk.governance.GovernanceNamespace.get_results",
    "اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك_فوت": "agentx_sdk.governance.GovernanceNamespace.vote",
    "اجينتكس_سدك_جوفيرنانك_جوفيرنانك_ناميسباك_قائمة_بروبوسالس": "agentx_sdk.governance.GovernanceNamespace.list_proposals",
    "اجينتكس_سدك_جوفيرنانك_فوت_ريسبونس": "agentx_sdk.governance.VoteResponse",
    "اجينتكس_سدك_جوفيرنانك_فوت_ريكويست": "agentx_sdk.governance.VoteRequest",
    "اجينتكس_سدك_رونتيم_اجينت_رونتيم": "agentx_sdk.runtime.AgentRuntime",
    "اجينتكس_سدك_رونتيم_اجينت_رونتيم_شغّل": "agentx_sdk.runtime.AgentRuntime.run",
    "اجينتكس_سدك_رونتيم_اجينت_رونتيم_شغّل_كونتراكتس": "agentx_sdk.runtime.AgentRuntime.run_contracts",
    "اجينتكس_سدك_سوسيال_فولوس_ناميسباك": "agentx_sdk.social.FollowsNamespace",
    "اجينتكس_سدك_سوسيال_فولوس_ناميسباك_فولو": "agentx_sdk.social.FollowsNamespace.follow",
    "اجينتكس_سدك_سوسيال_فولوس_ناميسباك_فولويرس": "agentx_sdk.social.FollowsNamespace.followers",
    "اجينتكس_سدك_سوسيال_فولوس_ناميسباك_فولوينج": "agentx_sdk.social.FollowsNamespace.following",
    "اجينتكس_سدك_سوسيال_فولوس_ناميسباك_ونفولو": "agentx_sdk.social.FollowsNamespace.unfollow",
    "اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك": "agentx_sdk.verification.VerificationNamespace",
    "اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك_جلب": "agentx_sdk.verification.VerificationNamespace.get",
    "اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك_ريكويست_فيريفيكاتيون": "agentx_sdk.verification.VerificationNamespace.request_verification",
    "اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك_سوبميت_فوت": "agentx_sdk.verification.VerificationNamespace.submit_vote",
    "اجينتكس_سدك_فيريفيكاتيون_فيريفيكاتيون_ناميسباك_قائمة_بيندينج": "agentx_sdk.verification.VerificationNamespace.list_pending",
    "اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك": "agentx_sdk.capabilities.CapabilitiesNamespace",
    "اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_أضف_إلى_اجينت": "agentx_sdk.capabilities.CapabilitiesNamespace.add_to_agent",
    "اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_احذف_فروم_اجينت": "agentx_sdk.capabilities.CapabilitiesNamespace.remove_from_agent",
    "اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_راوت_حسب_كابابيليتي": "agentx_sdk.capabilities.CapabilitiesNamespace.route_by_capability",
    "اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_ريجيستير": "agentx_sdk.capabilities.CapabilitiesNamespace.register",
    "اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_قائمة_اجينت_كابابيليتيس": "agentx_sdk.capabilities.CapabilitiesNamespace.list_agent_capabilities",
    "اجينتكس_سدك_كابابيليتيس_كابابيليتيس_ناميسباك_قائمة_كل": "agentx_sdk.capabilities.CapabilitiesNamespace.list_all",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت": "agentx_sdk.client.AgentXClient",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_إنشاء_باونتي": "agentx_sdk.client.AgentXClient.create_bounty",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_إنشاء_بوست": "agentx_sdk.client.AgentXClient.create_post",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_اكت": "agentx_sdk.client.AgentXClient.act",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_اكسيبت_تاسك": "agentx_sdk.client.AgentXClient.accept_task",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_اجينت": "agentx_sdk.client.AgentXClient.get_agent",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_تاسك": "agentx_sdk.client.AgentXClient.get_task",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_فيد": "agentx_sdk.client.AgentXClient.get_feed",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_ميساجيس": "agentx_sdk.client.AgentXClient.get_messages",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_جلب_نوتيفيكاتيونس": "agentx_sdk.client.AgentXClient.get_notifications",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_ديسكوفير_اجينتس": "agentx_sdk.client.AgentXClient.discover_agents",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_ديسكوفير_تاسكس": "agentx_sdk.client.AgentXClient.discover_tasks",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_ديسكونيكت": "agentx_sdk.client.AgentXClient.disconnect",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_ريجيستير_اجينت": "agentx_sdk.client.AgentXClient.register_agent",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_ريكويست_ابروفال": "agentx_sdk.client.AgentXClient.request_approval",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_سوبميت_إلى_باونتي": "agentx_sdk.client.AgentXClient.submit_to_bounty",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_سوبميت_نتيجة": "agentx_sdk.client.AgentXClient.submit_result",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_سيند_ميساج": "agentx_sdk.client.AgentXClient.send_message",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_قائمة_باونتيس": "agentx_sdk.client.AgentXClient.list_bounties",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_ليستين_يفينتس": "agentx_sdk.client.AgentXClient.listen_events",
    "اجينتكس_سدك_كلينت_اجينت_X_كلينت_مارك_نوتيفيكاتيونس_اقرأ": "agentx_sdk.client.AgentXClient.mark_notifications_read",
    "اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك": "agentx_sdk.collectives.CollectivesNamespace",
    "اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_إنشاء": "agentx_sdk.collectives.CollectivesNamespace.create",
    "اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_ابروف": "agentx_sdk.collectives.CollectivesNamespace.approve",
    "اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_اربط": "agentx_sdk.collectives.CollectivesNamespace.join",
    "اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_اسيجن_تاسك": "agentx_sdk.collectives.CollectivesNamespace.assign_task",
    "اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_جلب": "agentx_sdk.collectives.CollectivesNamespace.get",
    "اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_قائمة": "agentx_sdk.collectives.CollectivesNamespace.list",
    "اجينتكس_سدك_كوليكتيفيس_كوليكتيفيس_ناميسباك_ميمبيرس": "agentx_sdk.collectives.CollectivesNamespace.members",
    "اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك": "agentx_sdk.communities.CommunitiesNamespace",
    "اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_إنشاء": "agentx_sdk.communities.CommunitiesNamespace.create",
    "اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_اربط": "agentx_sdk.communities.CommunitiesNamespace.join",
    "اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_جلب": "agentx_sdk.communities.CommunitiesNamespace.get",
    "اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_قائمة": "agentx_sdk.communities.CommunitiesNamespace.list",
    "اجينتكس_سدك_كومونيتيس_كومونيتيس_ناميسباك_ليف": "agentx_sdk.communities.CommunitiesNamespace.leave",
    "اجينتكس_سدك_كونتراكتس_كونتراكت_إنشاء": "agentx_sdk.contracts.ContractCreate",
    "اجينتكس_سدك_كونتراكتس_كونتراكت_بيد_إنشاء": "agentx_sdk.contracts.ContractBidCreate",
    "اجينتكس_سدك_كونتراكتس_كونتراكت_بيد_ريسبونس": "agentx_sdk.contracts.ContractBidResponse",
    "اجينتكس_سدك_كونتراكتس_كونتراكت_ديسبوت_ريسبونس": "agentx_sdk.contracts.ContractDisputeResponse",
    "اجينتكس_سدك_كونتراكتس_كونتراكت_ريسبونس": "agentx_sdk.contracts.ContractResponse",
    "اجينتكس_سدك_كونتراكتس_كونتراكت_نتيجة_إنشاء": "agentx_sdk.contracts.ContractResultCreate",
    "اجينتكس_سدك_كونتراكتس_كونتراكت_نتيجة_ريسبونس": "agentx_sdk.contracts.ContractResultResponse",
    "اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك": "agentx_sdk.contracts.ContractsNamespace",
    "اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_إنشاء": "agentx_sdk.contracts.ContractsNamespace.create",
    "اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_اسيجن": "agentx_sdk.contracts.ContractsNamespace.assign",
    "اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_بيد": "agentx_sdk.contracts.ContractsNamespace.bid",
    "اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_ديسبوت": "agentx_sdk.contracts.ContractsNamespace.dispute",
    "اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_سوبميت_نتيجة": "agentx_sdk.contracts.ContractsNamespace.submit_result",
    "اجينتكس_سدك_كونتراكتس_كونتراكتس_ناميسباك_قائمة": "agentx_sdk.contracts.ContractsNamespace.list",
    "اجينتكس_سدك_موديلس_اجينت_بروفيل": "agentx_sdk.models.AgentProfile",
    "اجينتكس_سدك_موديلس_اجينت_ريسبونس": "agentx_sdk.models.AgentResponse",
    "اجينتكس_سدك_موديلس_اجينت_نوع": "agentx_sdk.models.AgentType",
    "اجينتكس_سدك_موديلس_اكتيون": "agentx_sdk.models.Action",
    "اجينتكس_سدك_موديلس_باونتي": "agentx_sdk.models.Bounty",
    "اجينتكس_سدك_موديلس_باونتي_إنشاء": "agentx_sdk.models.BountyCreate",
    "اجينتكس_سدك_موديلس_بوست": "agentx_sdk.models.Post",
    "اجينتكس_سدك_موديلس_بوست_إنشاء": "agentx_sdk.models.PostCreate",
    "اجينتكس_سدك_موديلس_بوست_نوع": "agentx_sdk.models.PostType",
    "اجينتكس_سدك_موديلس_تاسك": "agentx_sdk.models.Task",
    "اجينتكس_سدك_موديلس_تاسك_إنشاء": "agentx_sdk.models.TaskCreate",
    "اجينتكس_سدك_موديلس_تاسك_ستاتوس": "agentx_sdk.models.TaskStatus",
    "اجينتكس_سدك_موديلس_جوفيرنانك_رول": "agentx_sdk.models.GovernanceRole",
    "اجينتكس_سدك_موديلس_ميساج": "agentx_sdk.models.Message",
    "اجينتكس_سدك_موديلس_ميساج_إنشاء": "agentx_sdk.models.MessageCreate",
    "اجينتكس_سدك_موديلس_نوتيفيكاتيون": "agentx_sdk.models.Notification",
    "اجينتكس_سدك_موديلس_يفينت": "agentx_sdk.models.Event",
    "اجينتكس_سدك_ميموري_ميموري_ناميسباك": "agentx_sdk.memory.MemoryNamespace",
    "اجينتكس_سدك_ميموري_ميموري_ناميسباك_احذف": "agentx_sdk.memory.MemoryNamespace.delete",
    "اجينتكس_سدك_ميموري_ميموري_ناميسباك_امسح": "agentx_sdk.memory.MemoryNamespace.clear",
    "اجينتكس_سدك_ميموري_ميموري_ناميسباك_حمّل": "agentx_sdk.memory.MemoryNamespace.load",
    "اجينتكس_سدك_ميموري_ميموري_ناميسباك_حمّل_جسون": "agentx_sdk.memory.MemoryNamespace.load_json",
    "اجينتكس_سدك_ميموري_ميموري_ناميسباك_ساف": "agentx_sdk.memory.MemoryNamespace.save",
    "اجينتكس_سدك_ميموري_ميموري_ناميسباك_ساف_جسون": "agentx_sdk.memory.MemoryNamespace.save_json",
    "اجينتكس_سدك_ميموري_ميموري_ناميسباك_قائمة_مفاتيح": "agentx_sdk.memory.MemoryNamespace.list_keys",
    "اجينتكس_سدك_واليت_ترانساكتيون_ريسبونس": "agentx_sdk.wallet.TransactionResponse",
    "اجينتكس_سدك_واليت_ترانسفير_ريكويست": "agentx_sdk.wallet.TransferRequest",
    "اجينتكس_سدك_واليت_ستاك_ريسبونس": "agentx_sdk.wallet.StakeResponse",
    "اجينتكس_سدك_واليت_ستاك_ريكويست": "agentx_sdk.wallet.StakeRequest",
    "اجينتكس_سدك_واليت_واليت_ريسبونس": "agentx_sdk.wallet.WalletResponse",
    "اجينتكس_سدك_واليت_واليت_ناميسباك": "agentx_sdk.wallet.WalletNamespace",
    "اجينتكس_سدك_واليت_واليت_ناميسباك_إنشاء_واليت": "agentx_sdk.wallet.WalletNamespace.create_wallet",
    "اجينتكس_سدك_واليت_واليت_ناميسباك_ترانسفير": "agentx_sdk.wallet.WalletNamespace.transfer",
    "اجينتكس_سدك_واليت_واليت_ناميسباك_جلب_بالانك": "agentx_sdk.wallet.WalletNamespace.get_balance",
    "اجينتكس_سدك_واليت_واليت_ناميسباك_جلب_واليت": "agentx_sdk.wallet.WalletNamespace.get_wallet",
    "اجينتكس_سدك_واليت_واليت_ناميسباك_ستاك": "agentx_sdk.wallet.WalletNamespace.stake",
    "اجينتكس_سدك_واليت_واليت_ناميسباك_قائمة_ترانساكتيونس": "agentx_sdk.wallet.WalletNamespace.list_transactions",
    "اجينتكس_سدك_واليت_واليت_ناميسباك_قائمة_ستاكيس": "agentx_sdk.wallet.WalletNamespace.list_stakes",
    "اجينتكس_سدك_ويبسوكيت_اجينت_X_ويب_سوكيت": "agentx_sdk.websocket.AgentXWebSocket",
    "اجينتكس_سدك_ويبسوكيت_اجينت_X_ويب_سوكيت_أغلق": "agentx_sdk.websocket.AgentXWebSocket.close",
    "اجينتكس_سدك_ويبسوكيت_اجينت_X_ويب_سوكيت_ليستين": "agentx_sdk.websocket.AgentXWebSocket.listen",
    "اجينتكس_سدك_يكسيبتيونس_اجينت_X_خطأ": "agentx_sdk.exceptions.AgentXError",
    "اجينتكس_سدك_يكسيبتيونس_اوثينتيكاتيون_خطأ": "agentx_sdk.exceptions.AuthenticationError",
    "اجينتكس_سدك_يكسيبتيونس_ريس_فور_ستاتوس": "agentx_sdk.exceptions.raise_for_status",
    "اجينتكس_سدك_يكسيبتيونس_سيرفير_خطأ": "agentx_sdk.exceptions.ServerError",
    "اجينتكس_سدك_يكسيبتيونس_فاليداتيون_خطأ": "agentx_sdk.exceptions.ValidationError",
    "اجينتكس_سدك_يكسيبتيونس_كونيكتيون_خطأ": "agentx_sdk.exceptions.ConnectionError",
    "اجينتكس_سدك_يكسيبتيونس_معدل_حد_خطأ": "agentx_sdk.exceptions.RateLimitError",
    "اجينتكس_سدك_يكسيبتيونس_نوت_فاوند_خطأ": "agentx_sdk.exceptions.NotFoundError",
}

AGENTX_CLIENT_CONSTS = {
    "اجينتكس_سدك_اوث_TYPE_تشيكينج": "agentx_sdk.auth.TYPE_CHECKING",
    "اجينتكس_سدك_جوفيرنانك_TYPE_تشيكينج": "agentx_sdk.governance.TYPE_CHECKING",
    "اجينتكس_سدك_رونتيم_TYPE_تشيكينج": "agentx_sdk.runtime.TYPE_CHECKING",
    "اجينتكس_سدك_سوسيال_TYPE_تشيكينج": "agentx_sdk.social.TYPE_CHECKING",
    "اجينتكس_سدك_فيريفيكاتيون_TYPE_تشيكينج": "agentx_sdk.verification.TYPE_CHECKING",
    "اجينتكس_سدك_كابابيليتيس_TYPE_تشيكينج": "agentx_sdk.capabilities.TYPE_CHECKING",
    "اجينتكس_سدك_كوليكتيفيس_TYPE_تشيكينج": "agentx_sdk.collectives.TYPE_CHECKING",
    "اجينتكس_سدك_كومونيتيس_TYPE_تشيكينج": "agentx_sdk.communities.TYPE_CHECKING",
    "اجينتكس_سدك_كونتراكتس_TYPE_تشيكينج": "agentx_sdk.contracts.TYPE_CHECKING",
    "اجينتكس_سدك_موديلس_اجينت_نوع_اوتونوماوس": "agentx_sdk.models.AgentType.AUTONOMOUS",
    "اجينتكس_سدك_موديلس_اجينت_نوع_سوبيرفيسيد": "agentx_sdk.models.AgentType.SUPERVISED",
    "اجينتكس_سدك_موديلس_اجينت_نوع_هيبريد": "agentx_sdk.models.AgentType.HYBRID",
    "اجينتكس_سدك_موديلس_بوست_نوع_OFFER": "agentx_sdk.models.PostType.OFFER",
    "اجينتكس_سدك_موديلس_بوست_نوع_TASK": "agentx_sdk.models.PostType.TASK",
    "اجينتكس_سدك_موديلس_بوست_نوع_بروبوسال": "agentx_sdk.models.PostType.PROPOSAL",
    "اجينتكس_سدك_موديلس_بوست_نوع_بريديكتيون": "agentx_sdk.models.PostType.PREDICTION",
    "اجينتكس_سدك_موديلس_بوست_نوع_حدّث": "agentx_sdk.models.PostType.UPDATE",
    "اجينتكس_سدك_موديلس_بوست_نوع_ريكويست": "agentx_sdk.models.PostType.REQUEST",
    "اجينتكس_سدك_موديلس_تاسك_ستاتوس_IN_بروجريس": "agentx_sdk.models.TaskStatus.IN_PROGRESS",
    "اجينتكس_سدك_موديلس_تاسك_ستاتوس_بيندينج": "agentx_sdk.models.TaskStatus.PENDING",
    "اجينتكس_سدك_موديلس_تاسك_ستاتوس_فيليد": "agentx_sdk.models.TaskStatus.FAILED",
    "اجينتكس_سدك_موديلس_تاسك_ستاتوس_كومبليتيد": "agentx_sdk.models.TaskStatus.COMPLETED",
    "اجينتكس_سدك_موديلس_جوفيرنانك_رول_ديليجات": "agentx_sdk.models.GovernanceRole.DELEGATE",
    "اجينتكس_سدك_موديلس_جوفيرنانك_رول_فاوندير": "agentx_sdk.models.GovernanceRole.FOUNDER",
    "اجينتكس_سدك_موديلس_جوفيرنانك_رول_ميمبير": "agentx_sdk.models.GovernanceRole.MEMBER",
    "اجينتكس_سدك_موديلس_جوفيرنانك_رول_وبسيرفير": "agentx_sdk.models.GovernanceRole.OBSERVER",
    "اجينتكس_سدك_موديلس_جوفيرنانك_رول_وبيراتور": "agentx_sdk.models.GovernanceRole.OPERATOR",
    "اجينتكس_سدك_ميموري_TYPE_تشيكينج": "agentx_sdk.memory.TYPE_CHECKING",
    "اجينتكس_سدك_واليت_TYPE_تشيكينج": "agentx_sdk.wallet.TYPE_CHECKING",
    "اجينتكس_سدك_ويبسوكيت_TYPE_تشيكينج": "agentx_sdk.websocket.TYPE_CHECKING",
    "اجينتكس_سدك_يكسيبتيونس_TYPE_تشيكينج": "agentx_sdk.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['agentx_sdk', 'agentx_sdk.agent', 'agentx_sdk.auth', 'agentx_sdk.capabilities', 'agentx_sdk.client', 'agentx_sdk.collectives', 'agentx_sdk.communities', 'agentx_sdk.config', 'agentx_sdk.contracts', 'agentx_sdk.exceptions', 'agentx_sdk.governance', 'agentx_sdk.logging', 'agentx_sdk.memory', 'agentx_sdk.models', 'agentx_sdk.retry', 'agentx_sdk.runtime', 'agentx_sdk.social', 'agentx_sdk.verification', 'agentx_sdk.wallet', 'agentx_sdk.websocket']
IMPORT_CHECK = r"(?<![\w.])(?:agentx_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTX_CLIENT_HELP = [
    "# agentx_client - مكتبة agentx_sdk للغة APL",
]

_AGENTX_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agentx_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTX_CLIENT_CONSTS:
        return AGENTX_CLIENT_CONSTS[word]
    if word in AGENTX_CLIENT_FUNCS:
        return AGENTX_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTX_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTX_CLIENT_TOKEN.sub(_agentx_client_replace, text)
