import express from 'express';
import pg from 'pg';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const {Pool}=pg,root=path.dirname(fileURLToPath(import.meta.url)),app=express();
const csv=f=>fs.readFileSync(path.join(root,'data',f),'utf8').trim().split(/\r?\n/).slice(1).map(x=>x.split(','));
const campaigns=csv('campaigns.csv').map(x=>({id:+x[0],name:x[1],channel:x[2],objective:x[3]}));
const ads=csv('ad_performance_daily.csv').map(x=>({date:x[0],campaign:+x[1],impressions:+x[2],clicks:+x[3],spend:+x[4],leads:+x[5],conversions:+x[6],revenue:+x[7]}));
const social=csv('social_media_daily.csv').map(x=>({date:x[0],platform:x[1],reach:+x[4],engagements:+x[5],new_followers:+x[3]}));
const latest=ads.at(-1).date;
function report(q){const end=q.end||latest,start=q.start||new Date(new Date(end).getTime()-6*864e5).toISOString().slice(0,10),channels=q.channel?q.channel.split(','):[],platforms=q.platform?q.platform.split(','):[],a=ads.filter(x=>x.date>=start&&x.date<=end&&(!channels.length||channels.includes(campaigns.find(c=>c.id===x.campaign)?.channel))),s=social.filter(x=>x.date>=start&&x.date<=end&&(!platforms.length||platforms.includes(x.platform))),total=a.reduce((z,x)=>{for(const k of ['spend','revenue','leads','conversions','clicks','impressions'])z[k]+=x[k];return z},{spend:0,revenue:0,leads:0,conversions:0,clicks:0,impressions:0}),trend={};a.forEach(x=>{trend[x.date]??={date:x.date,revenue:0,leads:0,conversions:0};for(const k of ['revenue','leads','conversions'])trend[x.date][k]+=x[k]});const by={},soc={};a.forEach(x=>{const k=campaigns.find(c=>c.id===x.campaign)?.channel||'Other';by[k]??={channel:k,spend:0,revenue:0,leads:0};by[k].spend+=x.spend;by[k].revenue+=x.revenue;by[k].leads+=x.leads});s.forEach(x=>{soc[x.platform]??={platform:x.platform,reach:0,engagements:0,new_followers:0};soc[x.platform].reach+=x.reach;soc[x.platform].engagements+=x.engagements;soc[x.platform].new_followers+=x.new_followers});return{range:{start,end},total,roas:total.spend?total.revenue/total.spend:0,cpa:total.conversions?total.spend/total.conversions:0,trend:Object.values(trend),channels:Object.values(by).map(x=>({...x,roas:x.spend?x.revenue/x.spend:0})).sort((a,b)=>b.revenue-a.revenue),social:Object.values(soc)}}
app.get('/api/health',(_,r)=>r.json({ok:true,database:Boolean(process.env.DATABASE_URL),rows:{ads:ads.length,social:social.length}}));
app.get('/api/marketing',(req,r)=>r.json(report(req.query)));
app.get('/api/filters',(_,r)=>r.json({latest,channels:[...new Set(campaigns.map(x=>x.channel))],platforms:[...new Set(social.map(x=>x.platform))]}));
app.use(express.static(root));const port=process.env.PORT||80;app.listen(port,()=>console.log('Marketing BI listening on '+port));
