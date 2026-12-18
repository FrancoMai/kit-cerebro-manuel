import meta_ads as m, json
def g(p,params=None):
    try: return m._pedir("GET",p,params)
    except Exception as e: return "ERR "+str(e)
C="<ID>"; S="<ID>"
A=["<ID>","<ID>","<ID>","<ID>"]
print(json.dumps(g(C,{"fields":"name,status,effective_status,daily_budget,lifetime_budget,objective,promoted_object,bid_strategy,account_id,special_ad_categories"}),ensure_ascii=False))
print(json.dumps(g(S,{"fields":"name,status,effective_status,daily_budget,start_time,end_time,targeting,promoted_object,attribution_spec,optimization_goal,billing_event,bid_strategy,destination_type"}),ensure_ascii=False))
for a in A:
    print(json.dumps(g(a,{"fields":"name,status,effective_status,configured_status,adset_id,campaign_id,issues_info,ad_review_feedback,creative{id,name,object_story_id,effective_object_story_id,object_story_spec,asset_feed_spec,url_tags,call_to_action_type,degrees_of_freedom_spec,contextual_multi_ads,format_transformation_spec,creative_sourcing_spec,advantage_plus_creative_enhancements,instagram_user_id,title,body}"}),ensure_ascii=False))
print(json.dumps(g("act_<CUENTA_META>",{"fields":"account_status,disable_reason,funding_source,funding_source_details"}),ensure_ascii=False))
print(json.dumps(g(C+"/ads",{"fields":"id,effective_status","limit":50}),ensure_ascii=False))
print(json.dumps(g(C+"/adsets",{"fields":"id,effective_status","limit":50}),ensure_ascii=False))
